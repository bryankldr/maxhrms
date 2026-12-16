# Instalasi Windows

Panduan lengkap instalasi MAX HRMS di Windows 10/11. Ada tiga jalur — pilih sesuai kebutuhan:

| Opsi | Cocok untuk | Prasyarat |
|---|---|---|
| **A. Portable Bundle** | User non-teknis, production 1 PC | **Tidak ada** — semua embedded |
| **B. Docker** | Dev & production, tim teknis | Docker Desktop |
| **C. Native** | Dev / pilot kecil | Python 3.12/3.13 + Git Bash |

> **Rekomendasi:** User non-teknis → **Opsi A**. Development/production serius → Docker atau Native + systemd (Linux).

---

## Opsi A — Portable Bundle (termudah)

> Tidak perlu install Python, PostgreSQL, atau apa pun — semuanya sudah embedded dalam satu ZIP (`MAX-HRMS-Portable.zip`).

### Isi bundle

```
MAX-HRMS-Portable.zip
├── setup.bat               ← jalankan pertama kali
├── start.bat               ← start manual
├── stop.bat                ← MATIKAN total (instant)
├── install-service.bat     ← install Windows Service (Task Scheduler)
├── uninstall-service.bat   ← hapus service
├── autostart-on/off.bat    ← toggle autostart saat login
├── python\    ← Python 3.12 embedded
├── postgres\  ← PostgreSQL embedded (OPSIONAL)
├── deps\      ← semua library Python
└── app\       ← source code MAX HRMS + media (APK mobile) + docs
```

### Instalasi (3 langkah)

1. **Extract** ZIP ke folder pilihan, misal `C:\MAX-HRMS`
2. **Double-click `setup.bat`** → pilih database:
   - `ENTER` = **SQLite** (ringan, tanpa service database — recommended untuk 1 PC / tim kecil)
   - `pg` + `ENTER` = **PostgreSQL** (lebih tangguh untuk multi-user / data besar)
3. **Pilih mode jalan** saat ditanya:
   - `[S]` **Service** — RECOMMENDED produksi: jalan saat boot **sebelum login**, auto-restart jika crash (butuh Administrator, UAC sekali)
   - `[L]` Autostart saat login user — cukup double-click, tanpa admin
   - `[N]` Manual — jalankan `start.bat` setiap hari

Setup otomatis: generate `.env` + password acak, migrasi database, collectstatic.

### Akses dari perangkat lain (LAN)

Setelah `setup.bat`, aplikasi **otomatis bisa diakses dari HP/PC lain** di jaringan yang sama:

- URL: `http://<IP-KOMPUTER>:8001` — IP otomatis dideteksi dan ditulis ke `ALLOWED_HOSTS` saat setup
- `setup.bat` menjalankan `enable-lan.bat` yang menambah **Windows Firewall rule** untuk port 8001 (butuh Administrator sekali via UAC)
- Install existing (sebelum fitur ini): jalankan `enable-lan.bat` manual — memperbarui firewall + `.env` dengan IP saat ini, lalu restart app
- Jika IP komputer berubah (DHCP), jalankan `enable-lan.bat` lagi untuk memperbarui `ALLOWED_HOSTS`
- Android: buka `http://<IP-KOMPUTER>:8001` di browser HP → download APK dari halaman login

### Aktivasi License

Aplikasi berjalan **Trial 30 hari** otomatis. Untuk aktivasi penuh, buka
`http://localhost:8001/license/` → kirim ID Mesin + Fingerprint ke vendor →
paste kode `MHMR-...`. Detail: [license.md](./license).

### Akses & penggunaan

- App: `http://localhost:8001` (lokal) atau `http://<IP-KOMPUTER>:8001` (LAN)
- Login → wizard membuat admin pertama (`DB_INIT_PASSWORD` digenerate otomatis, ada di `app\.env`)
- **APK Android** bisa didownload langsung dari halaman login di HP/tablet
- Dokumentasi web tersedia di **`/docs/`** pada domain yang sama

### Backup & restore

- **SQLite**: copy file `data\maxhrms.sqlite3` (stop app dulu)
- **PostgreSQL**: `postgres\bin\pg_dump.exe` tersedia, atau via UI **Settings → Backup**
- Restore via UI **Settings → Backup → Restore**

### Menghentikan / mematikan

- **`stop.bat`** — matikan total instant (web + postgres + task service)
- Service mode: task auto-start lagi saat boot — hapus permanen via `uninstall-service.bat`

### Catatan penting

- Jangan hapus folder `python\`, `postgres\`, `deps\`, `app\`
- `data\` berisi database — **backup berkala**
- Mode Service berjalan sebagai `SYSTEM` — file di `data\` dimiliki SYSTEM (perlu admin untuk edit manual)
- Update bundle = extract ZIP baru di folder baru, lalu migrasi data lama via backup/restore

---

## Opsi B — Docker di Windows

### Prasyarat

1. **Docker Desktop for Windows** — https://www.docker.com/products/docker-desktop/
   - Centang **"Use WSL 2 instead of Hyper-V"** saat instalasi
   - Windows 10 build ≥ 19041 (cek `winver`), RAM 4GB+, disk 10GB+
2. **Git for Windows** — opsional untuk clone

Verifikasi:

```powershell
docker --version
docker compose version
```

### Jalankan

```powershell
# Ambil source code
git clone https://github.com/bryankldr/maxhrms.git
cd maxhrms

# Development stack (web + scheduler + PostgreSQL + Redis)
docker compose up --build
```

| Service | Fungsi | Port |
|---|---|---|
| `web` | Django + gunicorn | `http://localhost:8000` |
| `scheduler` | Background jobs | — |
| `db` | PostgreSQL 16 | internal |
| `redis` | Redis 7 | internal |

- Akses: **http://localhost:8000** → setup wizard admin pertama
- Migrasi + collectstatic otomatis saat first boot (±5 menit)
- Dokumentasi web: **http://localhost:8080** (service `docs`)

**Akses LAN (dev compose):** `ALLOWED_HOSTS=*` sudah aktif di dev compose → buka `http://<IP-KOMPUTER>:8000` dari perangkat lain langsung bisa. Docker Desktop mempublish port ke interface Windows — tinggal pastikan **Windows Firewall** mengizinkan port 8000 (Docker Desktop biasanya sudah prompt otomatis; jika tidak: `netsh advfirewall firewall add rule name="MAX-HRMS-8000" dir=in action=allow protocol=TCP localport=8000` sebagai Administrator). Untuk production overlay, set `ALLOWED_HOSTS` di `.env` ke IP/domain server.

### Perintah berguna

```powershell
docker compose ps              # status
docker compose logs -f web     # log aplikasi
docker compose down            # stop
docker compose down -v         # stop + HAPUS data (hati-hati!)
```

### Production di Windows

```powershell
copy .env.dist .env   # edit SECRET_KEY, password DB, ALLOWED_HOSTS, dll.
docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d
```

---

## Opsi C — Native Windows

> Cocok untuk development/pilot kecil. Untuk production tetap disarankan Docker atau Linux server.

### Cara termudah: installer interaktif

```powershell
.\install.bat    # pilih [1] Docker atau [2] Native
```

Installer otomatis: deteksi Python, buat venv, install dependencies, generate `.env` (SQLite), migrasi + collectstatic, **dan menjalankan `enable-lan.bat`** — firewall rule port 8000 + `ALLOWED_HOSTS` diisi IP LAN PC secara otomatis.

**Akses LAN:** setelah install, buka `http://<IP-KOMPUTER>:8000` dari HP/PC lain — sudah langsung bisa. Jika install lama atau IP berubah, jalankan `enable-lan.bat` manual (sekali sebagai Administrator untuk firewall).

### Manual

**Prasyarat:**

| Software | Versi | Keterangan |
|---|---|---|
| Python | **3.12 atau 3.13** | Wajib 3.12–3.14; di Windows **hindari 3.14** — beberapa package compiled (mis. PyMuPDF) belum punya wheel (issue #947). Centang "Add python.exe to PATH" |
| Git Bash | bawaan Git for Windows | Diperlukan untuk `start.sh` |
| PostgreSQL | 16+ | Opsional — hanya jika tidak mau SQLite |
| Redis | 7+ | Opsional — hanya untuk cache |

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.dist .env   # pastikan DB_ENGINE sqlite / DB_NAME aktif untuk SQLite
```

Migrasi (PowerShell, venv aktif):

```powershell
python manage.py migrate
python manage.py compilemessages
python manage.py collectstatic --noinput
```

Jalankan:

```powershell
# Terminal 1 — web
python manage.py runserver 0.0.0.0:8000
# Terminal 2 — scheduler (background jobs)
python manage.py run_scheduler
```

Atau via Git Bash dengan auto release-tasks: `./start.sh python manage.py runserver 0.0.0.0:8000`

---

## Troubleshooting Windows

| Gejala | Penyebab umum | Solusi |
|---|---|---|
| `pip install` gagal compile PyMuPDF/dll | Python 3.14 di Windows, tidak ada wheel | Pakai Python **3.12 atau 3.13** |
| `start.sh` error di PowerShell | Shell script butuh bash | Jalankan via **Git Bash**, atau `python manage.py ...` langsung |
| Error koneksi DB | `DATABASE_URL` mengarah ke host `db` (khusus Docker) | Hapus `DATABASE_URL`, pakai `DB_*` discrete vars |
| Port 8000/8001 dipakai | App lain jalan | Ganti port di `runserver`/`.env`, sesuaikan `ALLOWED_HOSTS`/`CSRF_TRUSTED_ORIGINS` |
| Docker Desktop gagal start | WSL2 belum aktif / virtualisasi mati | `wsl --install` + aktifkan Virtualization di BIOS |
| Static files 404 | `collectstatic` belum jalan | `python manage.py collectstatic --noinput` |
| `/docs/` kosong/redirect GitHub | Docs dist belum di-build | Docker: otomatis. Native: `npm run docs:build` atau set `DOCS_ROOT` |

## Referensi

- [Prerequisites](./prerequisites) — kebutuhan server & port
- [Quick Start](./quickstart) — Docker development
- [Production](./production) — deployment produksi (termasuk native + systemd)
- [Backup & Restore](./database-backup) — backup database & media
