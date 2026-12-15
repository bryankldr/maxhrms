# Arsitektur & Gambaran Umum

## Stack

| Layer | Teknologi |
|---|---|
| Framework | Django 5.2 (Python 3.12–3.14) |
| App server | Gunicorn + `run_scheduler` (background jobs) |
| Database | PostgreSQL 16 (SQLite didukung untuk dev kecil) |
| Cache/queue | Redis 7 (opsional — fallback locmem) |
| Reverse proxy | Nginx (hanya di production) |
| Container | Docker Compose, project name `maxhrms` |

## Service Compose

| Service | Image | Port | Fungsi |
|---|---|---|---|
| `web` | build dari `Dockerfile` | `8000` (dev) / `127.0.0.1:8000` (prod) | Django + gunicorn. Menjalankan migrate + compilemessages + collectstatic saat boot |
| `scheduler` | build yang sama | — | `python manage.py run_scheduler` — background jobs. **Tepat 1 replica** (jobs tidak idempotent) |
| `db` | `postgres:16-alpine` | internal only | PostgreSQL |
| `redis` | `redis:7-alpine` | internal only | Redis cache |
| `nginx` | `nginx:alpine` | `80` | Hanya production (profile `production` / prod overlay) |

## Volumes

| Volume | Isi | Penting untuk backup |
|---|---|---|
| `postgres_data` | Database PostgreSQL | ✅ Wajib |
| `media` | File upload user (dokumen, foto, dsb.) | ✅ Wajib |
| `staticfiles` | Static files hasil collectstatic | ❌ Regenerable |
| `redis_data` | Redis AOF | ❌ Opsional (cache) |

## Alur request (production)

```
Client → nginx:80 → web:8000 (gunicorn)
                    ↘ scheduler (jobs, no port)
web → db:5432 (postgres)
web → redis:6379 (cache)
```

- nginx hanya mem-proxy; static files diserve langsung dari volume `staticfiles`, `/media/` diproxy ke Django (ada proteksi auth — jangan di-serve langsung oleh nginx).
- Health check: `GET /health/` pada service `web` (`start_period` 10 menit untuk first boot).

## Kredensial default (dev saja — JANGAN dipakai produksi)

| Item | Dev default | Produksi |
|---|---|---|
| DB | `maxhrms_db` / `maxhrms_user` / `maxhrms_pass` | Set via `POSTGRES_*` + `DATABASE_URL` di `.env` |
| Redis | password `maxhrms_pass` | `REDIS_PASSWORD` + `REDIS_URL` di `.env` |
| SECRET_KEY | auto-generated saat boot jika kosong | Wajib set manual di `.env` |

## Lokasi file kunci

- `.env` — semua konfigurasi runtime (gitignored, jangan commit)
- `.env.dist` — template (dual-mode: produksi aktif + blok dev)
- `docker/entrypoint.sh` — auto SECRET_KEY + release tasks (migrate/compilemessages/collectstatic)
- `horilla/settings/` — konfigurasi Django (baca env vars)
- `PANDUAN_INSTALL_WINDOWS.md` — panduan instalasi Windows 10
