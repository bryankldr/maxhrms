# Security Hardening Checklist

## Wajib sebelum go-live

- [ ] `DEBUG=False` dan `HORILLA_ENV=production` di `.env`
- [ ] `SECRET_KEY` kuat & random (bukan default `change-me-*`)
- [ ] `DB_INIT_PASSWORD` unik & kuat — hanya dipakai sekali untuk init admin
- [ ] `POSTGRES_PASSWORD` & `REDIS_PASSWORD` kuat, sinkron dengan `DATABASE_URL`/`REDIS_URL`
- [ ] `ALLOWED_HOSTS` domain spesifik — **tidak boleh `*`**
- [ ] `CSRF_TRUSTED_ORIGINS` pakai `https://` domain produksi
- [ ] HTTPS aktif (reverse proxy + cert) + `SECURE_SSL_REDIRECT=True` + HSTS
- [ ] `.env` tidak masuk git (`git check-ignore .env` harus match)
- [ ] Port 8000 tidak diekspos ke internet (hanya via nginx/proxy)
- [ ] Firewall hanya buka 80/443

## Aplikasi

- [ ] Aktifkan 2FA untuk akun admin (Settings → Security)
- [ ] Buat akun per-user dengan role minimal (jangan share admin)
- [ ] Review role & permission — prinsip least privilege
- [ ] Matikan modul/addon yang tidak dipakai (LDAP, Meet, WhatsApp, dll.)
- [ ] `HORILLA_ALLOW_PYTHON_TAX_FORMULAS` tetap `False` kecuali memang perlu

## Infrastruktur

- [ ] SSH key-only (matikan password auth), non-root user dengan sudo terbatas
- [ ] `fail2ban` atau sejenisnya untuk SSH
- [ ] Update OS & Docker rutin
- [ ] Backup harian + uji restore (lihat database-backup.md)
- [ ] Monitoring log: `docker compose logs -f web` — waspadai error berulang
- [ ] `/health/` endpoint untuk uptime check

## Perlindungan bawaan yang sudah ada

- Rate limit login di nginx (`horilla_login` zone, 5 req/m + burst 10)
- Account lockout setelah failed login berulang
- XSS checks pada saved text
- Audit trail perubahan record
- `HORILLA_TRUSTED_PROXIES` — batasi siapa yang dipercaya X-Forwarded-For
- Security check saat startup: `horilla/settings/security.py` melempar error jika `DB_INIT_PASSWORD` masih default di mode produksi

## Incident response

1. Matikan akses: `docker compose ... stop web` atau block IP di firewall
2. Preserve logs: `docker compose logs > incident_$(date).log`
3. Cek audit trail di aplikasi (modul audit)
4. Rotate secrets: `SECRET_KEY`, password DB, `DB_INIT_PASSWORD`
5. Laporkan via [GitHub Security Advisories](https://github.com/bryankldr/maxhrms/security/advisories/new) (lihat SECURITY.md)
