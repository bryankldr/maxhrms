# Panduan Instalasi Horilla HRMS di Windows 10

Dokumen ini menjawab dua pertanyaan utama:

1. **Apakah Docker wajib?** → **Tidak wajib.** Docker adalah cara yang direkomendasikan dan paling mirip production, tetapi Horilla bisa jalan native di Windows 10 memakai SQLite (untuk development/ukuran kecil) atau PostgreSQL (untuk production).
2. **Apa saja opsinya?** → Dua jalur: **(A) Docker** dan **(B) Native Windows**.

---

## Perbandingan singkat

| Aspek | A. Docker | B. Native Windows |
|---|---|---|
| Komponen dibutuhkan | Docker Desktop saja | Python 3.12–3.13 + Git Bash (+ PostgreSQL opsional, Redis opsional) |
| Database | PostgreSQL 16 (otomatis via container) | SQLite (default, nol instalasi) atau PostgreSQL manual |
| Redis | Otomatis via container | Opsional — cache saja, tidak wajib |
| Cocok untuk | Development & production | Development / pilot kecil |
| Replikasi environment | Paling akurat | Bergantung setup manual |

> **Rekomendasi:** pakai **Docker** jika tujuannya production atau tim ≥ beberapa user. Pakai **Native + SQLite** untuk evaluasi/pengembangan cepat di satu PC Windows.

---

## Opsi A — Instalasi via Docker (direkomendasikan)

### A.1 Prasyarat

1. **Docker Desktop for Windows** — unduh dari https://www.docker.com/products/docker-desktop/
   - Saat instalasi centang **"Use WSL 2 instead of Hyper-V"** (default, lebih ringan).
   - Windows 10 harus build ≥ 19041 (cek: `winver`).
2. **Git for Windows** — https://git-scm.com/download/win (opsional, untuk clone).
3. RAM minimal 4 GB, disk 10 GB+.

### A.2 Verifikasi instalasi

Buka **PowerShell** atau **Command Prompt**:

```powershell
docker --version
docker compose version
```

Pastikan Docker Desktop sedang berjalan (ikon paus di system tray).

### A.3 Ambil source code

```powershell
cd C:\
git clone <url-repo-anda> horilla-hr
cd horilla-hr\horilla-hr-2.4.0
```

Atau extract ZIP source ke folder misal `C:\horilla`.

### A.4 Jalankan stack development

```powershell
docker compose up --build
```

Ini akan membangun image dan menjalankan 4 service:

| Service | Fungsi | Port |
|---|---|---|
| `web` | Django + gunicorn | `http://localhost:8000` |
| `scheduler` | Background jobs (satu replica) | — |
| `db` | PostgreSQL 16 | internal |
| `redis` | Redis 7 | internal |

> **Catatan:** `make dev` tidak jalan di Windows (Makefile butuh `make`). Gunakan `docker compose` langsung seperti di atas.

### A.5 Akses aplikasi

- Buka browser: **http://localhost:8000**
- Migrasi + collectstatic jalan otomatis saat container pertama start (bisa ±5 menit untuk database kosong).
- Login awal dibuat lewat setup wizard di halaman pertama.

### A.6 Perintah berguna

```powershell
docker compose ps              # status service
docker compose logs -f web     # log aplikasi
docker compose logs -f db      # log database
docker compose down            # stop semua
docker compose down -v         # stop + hapus data (HATI-HATI: data hilang)
```

### A.7 Production di Windows

```powershell
copy .env.dist .env   # edit SECRET_KEY, password DB, ALLOWED_HOSTS, dll.
docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d
```

Service `nginx` (profile `production`) akan melayani di port 80. Detail lengkap: `docker/README.md` dan `docker-compose.prod.yml`.

---

## Opsi B — Instalasi Native di Windows 10

> Cocok untuk development/pilot kecil. Untuk production tetap disarankan Docker atau Linux server.

### B.1 Prasyarat

| Software | Versi | Keterangan |
|---|---|---|
| Python | **3.12 atau 3.13** | Wajib 3.12–3.14; di Windows **hindari 3.14** — beberapa package compiled (mis. PyMuPDF) belum punya wheel dan akan gagal build dari source (lihat issue #947 di `requirements.txt`). Unduh: https://www.python.org/downloads/ |
| Git for Windows | terbaru | Opsional, untuk clone |
| Git Bash | bawaan Git for Windows | Diperlukan untuk `start.sh` |
| PostgreSQL | 16+ | **Opsional** — hanya jika tidak mau SQLite |
| Redis | 7+ | **Opsional** — hanya untuk cache |

Saat instal Python, **centang "Add python.exe to PATH"**.

### B.2 Verifikasi

```powershell
python --version     # harus 3.12.x atau 3.13.x
git --version
```

### B.3 Ambil source code

```powershell
cd C:\
git clone <url-repo-anda> horilla-hr
cd horilla-hr\horilla-hr-2.4.0
```

### B.4 Buat virtual environment & install dependencies

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> Jika `pip install` gagal di package compiled, kemungkinan Python terlalu baru — reinstall Python **3.12.x** dan ulangi dari venv baru.

### B.5 Konfigurasi `.env`

Copy template lalu edit:

```powershell
copy .env.dist .env
```

Untuk **SQLite** (paling mudah, tanpa database server), pastikan bagian DB memakai default atau set eksplisit:

```env
# biarkan DATABASE_URL kosong / tidak diset,
# dan pastikan baris ini aktif:
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=horilla_dev.sqlite3
```

Variabel penting lain yang perlu diisi:

```env
SECRET_KEY=ganti-dengan-string-acak-panjang
DEBUG=1                  # set 0 untuk pemakaian serius
ALLOWED_HOSTS=localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=http://localhost:8000
```

Untuk **PostgreSQL** (disarankan jika multi-user), set `DATABASE_URL`:

```env
DATABASE_URL=postgres://horilla_user:password_anda@localhost:5432/horilla_db
```

Redis **tidak wajib** — hanya uncomment `REDIS_URL` jika Redis terinstall dan mau dipakai untuk cache.

### B.6 Migrasi, compilemessages, collectstatic

Buka **Git Bash** di folder project (klik kanan → *Git Bash Here*), lalu:

```bash
cd /c/horilla-hr/horilla-hr-2.4.0
./start.sh python manage.py migrate
./start.sh python manage.py compilemessages
./start.sh python manage.py collectstatic --noinput
```

`start.sh` adalah shell script — **tidak jalan di PowerShell/cmd**, makanya dipakai via Git Bash. Alternatif tanpa start.sh (di PowerShell, venv sudah aktif):

```powershell
python manage.py migrate
python manage.py compilemessages
python manage.py collectstatic --noinput
```

### B.7 Menjalankan server

**Development (runserver):**

```powershell
# PowerShell, venv aktif
python manage.py runserver 0.0.0.0:8000
```

atau via Git Bash dengan auto release-tasks:

```bash
./start.sh python manage.py runserver 0.0.0.0:8000
```

**Production-like (gunicorn di Windows):**

```powershell
pip install gunicorn        # atau biarkan via requirements bila sudah ada
python manage.py migrate && python manage.py collectstatic --noinput
python -m gunicorn horilla.wsgi:application --bind 0.0.0.0:8000 --workers 3
```

> Catatan: `run_scheduler` (background jobs) perlu dijalankan di terminal terpisah:
> `python manage.py run_scheduler`

### B.8 Akses aplikasi

Buka **http://localhost:8000** → setup wizard membuat akun admin pertama.

---

## Troubleshooting Windows

| Gejala | Penyebab umum | Solusi |
|---|---|---|
| `pip install` gagal compile PyMuPDF/dll | Python 3.14 di Windows, tidak ada wheel | Pakai Python **3.12 atau 3.13** |
| `start.sh` error di PowerShell | Shell script butuh bash | Jalankan via **Git Bash**, atau pakai perintah `python manage.py ...` langsung |
| Error koneksi DB | `DATABASE_URL` mengarah ke host `db` (khusus Docker) | Hapus `DATABASE_URL`, pakai `DB_*` discrete vars |
| Port 8000 dipakai | App lain jalan | Ganti port: `runserver 0.0.0.0:8080` dan sesuaikan `ALLOWED_HOSTS`/`CSRF_TRUSTED_ORIGINS` |
| Docker Desktop gagal start | WSL2 belum aktif / virtualisasi mati | Aktifkan *Virtualization* di BIOS + `wsl --install` |
| Static files 404 | `collectstatic` belum jalan | Jalankan `python manage.py collectstatic --noinput` |

---

## Referensi

- `docker/README.md` — panduan Docker lengkap (arsitektur, scaling, backup, troubleshooting)
- `docker-compose.yml` — stack development (web + scheduler + postgres + redis)
- `docker-compose.prod.yml` — overlay production (nginx port 80)
- `.env.dist` — template semua variabel environment
- `Makefile` — shortcut `dev`/`prod` (butuh `make`, tidak tersedia native di Windows)
- `start.sh` — auto migrate + compilemessages + collectstatic untuk non-Docker
