"""Tests for the offline license activation system."""

import json
import os
import tempfile
import time
from datetime import date, timedelta
from unittest import mock

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from django.test import TestCase, override_settings

from license import services, state as state_store
from license.fingerprint import machine_fingerprint
from license.keys import (
    canonical_json,
    decode_key,
    encode_key,
    sign_payload,
    verify_signature,
)


def _test_keypair():
    priv = Ed25519PrivateKey.generate()
    priv_pem = priv.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    return priv, priv_pem


def _payload(**over):
    base = {
        "v": 1,
        "kid": "test-kid",
        "type": "perpetual",
        "customer": "Test Corp",
        "edition": "standard",
        "issued_at": date.today().isoformat(),
        "expires_at": None,
        "grace_days": 14,
        "max_users": 0,
        "max_employees": 0,
        "features": [],
        "machine_fp": None,
        "install_id": None,
        "trial": False,
    }
    base.update(over)
    return base


@override_settings(LICENSE_DIR=tempfile.mkdtemp())
class KeyCodecTests(TestCase):
    def test_sign_verify_roundtrip(self):
        _, priv_pem = _test_keypair()
        payload = _payload()
        # sign with test key, then patch vendor pub key for verify
        sig = sign_payload(payload, priv_pem)
        pub_key = serialization.load_pem_private_key(
            priv_pem, password=None
        ).public_key()
        pub_pem = pub_key.public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode()
        with mock.patch("license.keys.VENDOR_PUBLIC_KEY_PEM", pub_pem):
            self.assertTrue(verify_signature(payload, sig))
            self.assertFalse(verify_signature(_payload(customer="Evil"), sig))

    def test_encode_decode_compact(self):
        payload = _payload()
        sig = "c2ln"
        key = encode_key(payload, sig)
        self.assertTrue(key.startswith("MHMR-"))
        p2, s2 = decode_key(key)
        self.assertEqual(p2["customer"], "Test Corp")
        self.assertEqual(s2, sig)
        # dashes/spaces optional
        p3, _ = decode_key(key.replace("-", " "))
        self.assertEqual(p3["kid"], "test-kid")

    def test_decode_lic_json(self):
        doc = {"payload": _payload(), "signature": "c2ln"}
        p, s = decode_key(json.dumps(doc))
        self.assertEqual(s, "c2ln")

    def test_decode_rejects_garbage(self):
        with self.assertRaises(ValueError):
            decode_key("")
        with self.assertRaises(ValueError):
            decode_key("not-a-key")
        with self.assertRaises(ValueError):
            decode_key("MHMR-!!!!")


@override_settings(LICENSE_DIR=tempfile.mkdtemp())
class StateTests(TestCase):
    def setUp(self):
        state_store.save_state(state_store._default_state())

    def test_state_persists_and_hmac(self):
        st = state_store.load_state()
        st["trial_started_at"] = time.time()
        state_store.save_state(st)
        st2 = state_store.load_state()
        self.assertIsNotNone(st2["trial_started_at"])

    def test_tampered_state_resets(self):
        st = state_store.load_state()
        st["trial_started_at"] = time.time() - 999999
        state_store.save_state(st)
        # tamper file directly
        path = state_store._state_path()
        doc = json.load(open(path))
        doc["trial_started_at"] = time.time()
        json.dump(doc, open(path, "w"))
        st2 = state_store.load_state()
        # HMAC mismatch → defaults (trial_started_at None)
        self.assertIsNone(st2["trial_started_at"])


@override_settings(LICENSE_DIR=tempfile.mkdtemp(), LICENSE_TRIAL_DAYS=30,
                   LICENSE_GRACE_DAYS=14)
class StatusTests(TestCase):
    def _fresh_state(self):
        return state_store._default_state()

    def test_trial_active(self):
        st = self._fresh_state()
        st["trial_started_at"] = time.time()
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.TRIAL)
        self.assertAlmostEqual(status["days_left"], 30, delta=1)

    def test_trial_expiring(self):
        st = self._fresh_state()
        st["trial_started_at"] = time.time() - (30 - 3) * 86400
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.TRIAL_EXPIRING)

    def test_trial_grace_then_locked(self):
        st = self._fresh_state()
        st["trial_started_at"] = time.time() - (30 + 5) * 86400
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.TRIAL_GRACE)
        st["trial_started_at"] = time.time() - (30 + 20) * 86400
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.TRIAL_LOCKED)

    def test_perpetual_license_active(self):
        st = self._fresh_state()
        st["license"] = _payload()
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.ACTIVE)

    def test_subscription_expiring(self):
        st = self._fresh_state()
        st["license"] = _payload(
            type="subscription",
            expires_at=(date.today() + timedelta(days=10)).isoformat(),
        )
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.EXPIRING)

    def test_subscription_expired_locked(self):
        st = self._fresh_state()
        st["license"] = _payload(
            type="subscription",
            expires_at=(date.today() - timedelta(days=20)).isoformat(),
            grace_days=14,
        )
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.LOCKED)

    def test_clock_rollback_locks(self):
        st = self._fresh_state()
        st["trial_started_at"] = time.time()
        st["last_seen_at"] = time.time() + 100000  # future → rollback
        status = services.compute_status(st)
        self.assertEqual(status["state"], services.LOCKED)


@override_settings(LICENSE_DIR=tempfile.mkdtemp(), LICENSE_REQUIRED=True)
class ActivateTests(TestCase):
    def test_activate_rejects_bad_signature(self):
        result = services.activate("MHMR-invalid-key-data")
        self.assertFalse(result["ok"])

    def test_activate_stores_license(self):
        _, priv_pem = _test_keypair()
        payload = _payload(install_id=None, machine_fp=None)
        sig = sign_payload(payload, priv_pem)
        # Patch vendor pub key to test key
        pub_key = serialization.load_pem_private_key(
            priv_pem, password=None
        ).public_key()
        pub_pem = pub_key.public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode()
        with mock.patch("license.keys.VENDOR_PUBLIC_KEY_PEM", pub_pem):
            result = services.activate(encode_key(payload, sig))
        self.assertTrue(result["ok"])
        st = state_store.load_state()
        self.assertEqual(st["license"]["customer"], "Test Corp")

    def test_activate_rejects_foreign_install_id(self):
        _, priv_pem = _test_keypair()
        payload = _payload(install_id="some-other-install", machine_fp=None)
        sig = sign_payload(payload, priv_pem)
        pub_key = serialization.load_pem_private_key(
            priv_pem, password=None
        ).public_key()
        pub_pem = pub_key.public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode()
        with mock.patch("license.keys.VENDOR_PUBLIC_KEY_PEM", pub_pem):
            result = services.activate(encode_key(payload, sig))
        self.assertFalse(result["ok"])
        self.assertIn("instalasi lain", result["error"])

    def test_fingerprint_stable(self):
        fp1 = machine_fingerprint()
        fp2 = machine_fingerprint()
        self.assertEqual(fp1, fp2)
        self.assertTrue(fp1.startswith("sha256:"))
