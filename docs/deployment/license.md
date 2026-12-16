# Aktivasi License — MAX HRMS

MAX HRMS menggunakan sistem license offline berbasis tanda tangan digital
(Ed25519). Aplikasi berjalan dalam **mode Trial 30 hari** secara otomatis
saat pertama kali digunakan, lalu meminta aktivasi dengan kode license
yang sah.

## Cara Kerja (Ringkas)

- Setiap instalasi punya **ID Mesin** + **Fingerprint** unik yang tampil di
  halaman aktivasi (`/license/`).
- Vendor menerbitkan kode `MHMR-XXXX-...` yang terikat ke instalasi tersebut.
- Verifikasi 100% offline — tidak perlu internet.
- License types: `perpetual` (tidak kedaluwarsa), `subscription`
  (expires_at + grace period), `trial-key` (evaluasi singkat).
- Setelah `expires_at` lewat → grace period (`grace_days`, default 14 hari)
  → aplikasi terkunci sampai key baru diaktivasi.
- Clock dimundurkan → aplikasi terkunci otomatis (anti-tamper).

## Untuk Customer

1. Buka `http://<server>:<port>/license/` — atau link "Aktivasi" di banner.
2. Kirim **ID Mesin** + **Fingerprint** ke vendor.
3. Terima kode `MHMR-...` atau file `.lic` → paste/upload di halaman yang sama.
4. Selesai — banner trial hilang, aplikasi full.

Jika server dipindah/ganti hardware: `install_id` tetap sama (ikut backup
`data/` atau `media/license/`), tapi fingerprint berubah → aplikasi tetap
jalan dengan peringatan `hardware_changed`. Minta vendor re-issue key.

## Untuk Vendor — Generate Key

Private key vendor disimpan di `~/.config/maxhrms/license_private_key.pem`
(atau env `LICENSE_PRIVATE_KEY_PATH`). **Jangan pernah** commit/distribusikan
file ini.

```bash
python manage.py license_generate \
  --type subscription \
  --customer "PT Maju Jaya" \
  --edition pro \
  --expires 2027-12-17 \
  --max-users 50 --max-employees 500 \
  --features payroll,biometric \
  --machine-fp sha256:<fingerprint-dari-customer> \
  --install-id <install-id-dari-customer> \
  --grace-days 14 \
  --output PT-MajuJaya-2027.lic
```

| Opsi | Keterangan |
|---|---|
| `--type` | `perpetual` / `subscription` / `trial-key` (wajib) |
| `--expires` | `YYYY-MM-DD` — wajib untuk subscription/trial-key |
| `--machine-fp` | `sha256:...` dari halaman aktivasi customer (binding) |
| `--install-id` | UUID instalasi customer — deteksi migrasi server |
| `--hardware-id` | Alternatif: digabung dengan `--install-id` untuk hitung fp |
| `--max-users` / `--max-employees` | 0 = unlimited |
| `--features` | comma-separated feature flags |
| `--trial` | tandai sebagai trial license (watermark UI) |
| `--output` | tulis `.lic` JSON; tanpa ini → print kode `MHMR-...` |
| `--confirm` | skip konfirmasi interaktif |

## Konfigurasi (.env)

| Variabel | Default | Keterangan |
|---|---|---|
| `LICENSE_REQUIRED` | `true` | `false` = matikan enforcement (dev only) |
| `LICENSE_TRIAL_DAYS` | `30` | panjang trial built-in |
| `LICENSE_GRACE_DAYS` | `14` | grace default jika key tidak set `grace_days` |
| `LICENSE_DIR` | `media/license/` | lokasi `install_id`, `state.json`, `license.lic` — harus persisten |

## File State

| File | Isi |
|---|---|
| `<LICENSE_DIR>/install_id` | UUID instalasi (anchor fingerprint) |
| `<LICENSE_DIR>/state.json` | trial start, last_seen, activated payload (HMAC-signed) |
| `<LICENSE_DIR>/license.lic` | key teraktivasi (signed payload, untuk audit/backup) |

## Catatan Keamanan

- Private key vendor = satu-satunya rahasia. Public key ter-embed di
  `license/keys.py` — tidak bisa forge key tanpa private key.
- Client-side licensing menargetkan pencegahan piracy kasual + manajemen
  customer honest — bukan DRM absolut.
- State file di-HMAC dengan `SECRET_KEY` + `install_id` — edit manual
  terdeteksi dan direset.
