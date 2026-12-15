# Quick Start (Docker Development)

Cara tercepat menjalankan MAX HRMS untuk development/evaluasi.

## 1. Clone

```bash
git clone https://github.com/bryankldr/maxhrms.git
cd maxhrms
```

## 2. Jalankan stack

```bash
docker compose up --build
```

Service yang berjalan: `web` (Django), `scheduler` (background jobs), `db` (PostgreSQL 16), `redis`. Compose project name: `maxhrms`.

> **First boot** butuh beberapa menit — migrasi penuh + collectstatic berjalan sebelum web bind port. Tunggu log `web` menunjukkan server up.

## 3. Akses

- App: http://localhost:8000
- Health check: http://localhost:8000/health/

## 4. Inisialisasi admin pertama

Di halaman sign-in ada tombol **Initialize Database**. Masukkan `DB_INIT_PASSWORD` (default dev: `dev-init-password-change-in-production`, ada di `docker-compose.yml` environment `web`), lalu buat akun administrator.

## Perintah berguna

```bash
docker compose ps              # status service
docker compose logs -f web     # log aplikasi
docker compose logs -f db      # log database
docker compose exec web bash   # shell di container app
docker compose exec db psql -U maxhrms_user -d maxhrms_db   # shell PostgreSQL
docker compose down            # stop semua service
docker compose down -v         # stop + HAPUS semua data (hati-hati!)
```

## Mode development tanpa Docker (opsional)

Lihat [windows.md](windows.md) untuk Windows, atau untuk Linux/macOS:

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.dist .env   # uncomment blok DEV MODE (SQLite, tanpa Redis)
./start.sh python manage.py runserver 0.0.0.0:8000   # terminal 1
python manage.py run_scheduler                        # terminal 2
```
