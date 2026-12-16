# Production Deployment

## 1. Siapkan `.env`

```bash
cp .env.dist .env
```

`.env.dist` adalah template **dual-mode** — bagian atas adalah mode produksi (aktif), blok "DEV MODE" di bawahnya dikomentari untuk development lokal.

### Variabel wajib produksi

| Variabel | Keterangan |
|---|---|
| `SECRET_KEY` | String acak panjang. Generate: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` |
| `DEBUG` | `False` |
| `HORILLA_ENV` | `production` — mengaktifkan security gates |
| `ALLOWED_HOSTS` | Domain/IP server, koma-separated, **tanpa `*`**. Contoh: `hrma.example.com,www.hrma.example.com` |
| `CSRF_TRUSTED_ORIGINS` | Harus include scheme. Contoh: `https://hrma.example.com` |
| `DATABASE_URL` | `postgres://USER:PASS@db:5432/DBNAME` — host `db` = service compose |
| `POSTGRES_DB` / `POSTGRES_USER` / `POSTGRES_PASSWORD` | Harus sinkron dengan `DATABASE_URL` (dipakai service `db`) |
| `DB_INIT_PASSWORD` | Password untuk tombol **Initialize Database** di halaman sign-in — wajib unik & kuat |
| `REDIS_PASSWORD` / `REDIS_URL` | Sinkron; Redis dipakai cache + jobs |
| `TIME_ZONE` | Default `Asia/Jakarta` |

### Variabel opsional penting

| Variabel | Default | Keterangan |
|---|---|---|
| `SECURE_SSL_REDIRECT` | `False` | Set `True` setelah HTTPS aktif |
| `SECURE_HSTS_SECONDS` | unset | `31536000` setelah HTTPS stabil |
| `HORILLA_TRUSTED_PROXIES` | `nginx` (di prod overlay) | Proxy yang dipercaya untuk X-Forwarded-For |
| `GUNICORN_WORKERS` | auto | Jumlah worker gunicorn |
| `HORILLA_REQUIRE_SCHEDULER` | `0` | `1` = `/ready/` return 503 jika scheduler mati (hati-hati dengan load balancer) |
| `HORILLA_SCHEDULER_HISTORY_DAYS` | `7` | Retensi histori job |

> **Jangan commit `.env`** — sudah di `.gitignore`. Backup `.env` di tempat aman terpisah dari repo.

## 2. Jalankan production stack

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d
```

Atau via Make (butuh `make`): `make prod`

Perbedaan prod overlay vs dev:

- `DEBUG=0`, `HORILLA_ENV=production`
- **Tanpa bind-mount source** — image berisi kode ter-build (update via `git pull` + rebuild)
- Port web hanya `127.0.0.1:8000` — tidak terekspos langsung
- `nginx` aktif di port 80 (profiles di-reset oleh overlay)
- Semua env dibaca dari `.env` (`env_file` + `environment: !override`)

## 3. Verifikasi

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml ps
docker compose -f docker-compose.yml -f docker-compose.prod.yml logs -f web
curl -I http://localhost/health/    # via nginx
curl -I http://127.0.0.1:8000/health/  # direct ke web
```

First boot: migrasi penuh + collectstatic bisa ±5–10 menit. Healthcheck `web` punya `start_period` 10 menit — nginx menunggu sampai sehat.

## 4. Inisialisasi

Buka `http://<domain-anda>/` → **Initialize Database** → masukkan `DB_INIT_PASSWORD` → buat admin pertama.

## 5. Update berkala

Lihat [upgrading.md](upgrading.md). Ringkasnya: `git pull` → `docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build` → migrasi jalan otomatis saat boot.

## 6. Produksi native (non-Docker, Linux)

Untuk server Linux tanpa Docker, install sebagai service systemd agar auto-start saat boot + auto-restart saat crash:

```bash
# Setelah install.sh mode Native (venv + .env siap)
sudo ./deploy/install-service.sh /path/ke/project
```

Membuat 2 unit:

| Unit | Fungsi |
|---|---|
| `maxhrms-web.service` | gunicorn :8000 via `start.sh` (migrate + compilemessages + collectstatic dulu), `Restart=always` |
| `maxhrms-scheduler.service` | `run_scheduler` background jobs, `Restart=always` |

Perintah:

```bash
systemctl status maxhrms-web maxhrms-scheduler   # status
journalctl -u maxhrms-web -f                     # log live
systemctl restart maxhrms-web                    # restart setelah update kode
systemctl stop maxhrms-web maxhrms-scheduler     # stop total
```

> Native production tetap butuh `.env` production (DEBUG=0, HORILLA_ENV=production, SECRET_KEY kuat, ALLOWED_HOSTS domain). SQLite **tidak direkomendasikan** untuk multi-user — pakai PostgreSQL via `DATABASE_URL`/`DB_*`.

## Catatan environment

- `DATABASE_URL` dan `POSTGRES_*` **harus sinkron** — keduanya dipakai (yang satu oleh Django, satunya oleh container postgres).
- Jika `DATABASE_URL` kosong, Django fallback ke `DB_*` discrete vars — bisa dipakai untuk SQLite (`DB_ENGINE=django.db.backends.sqlite3`, `DB_NAME=...`) tapi **tidak direkomendasikan untuk produksi multi-user**.
- Redis opsional untuk runserver dev, tapi **disarankan aktif di produksi** (cache + background jobs).
