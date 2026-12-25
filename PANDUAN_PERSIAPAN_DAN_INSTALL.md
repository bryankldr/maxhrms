# MAX HRMS — Panduan Persiapan & Instalasi (Windows Portable)

Panduan ini untuk **user non-teknis** yang akan menginstall MAX HRMS di komputer Windows. Ikuti berurutan — jangan lewati langkah, supaya tidak bingung.

---

## DAFTAR ISI

1. [Apa yang harus disiapkan SEBELUM install](#1-apa-yang-harus-disiapkan-sebelum-install)
2. [Memahami lisensi & trial 30 hari](#2-memahami-lisensi--trial-30-hari)
3. [Langkah instalasi](#3-langkah-instalasi)
4. [Setelah instalasi — akses aplikasi](#4-setelah-instalasi--akses-aplikasi)
5. [File konfigurasi `.env`](#5-file-konfigurasi-env)
6. [Aktivasi lisensi penuh](#6-aktivasi-lisensi-penuh)
7. [Mode jalan aplikasi (service / autostart / manual)](#7-mode-jalan-aplikasi)
8. [Backup & restore](#8-backup--restore)
9. [Troubleshooting umum](#9-troubleshooting-umum)

---

## 1. Apa yang harus disiapkan SEBELUM install

Siapkan semua ini dulu sebelum mulai. Tidak perlu instal apa pun di komputer — bundle sudah membawa semuanya.

### 1.1 Komputer (hardware)

| Kebutuhan | Minimum | Disarankan |
|---|---|---|
| OS | Windows 10 / 11 (64-bit) | Windows 10/11 64-bit terbaru |
| RAM | 4 GB | 8 GB ke atas |
| Disk kosong | 3 GB | 10 GB ke atas (untuk data & backup) |
| Internet | Untuk aktivasi lisensi & update | Stabil |

> **Catatan:** Aplikasi berjalan di port `8001`. Pastikan port ini tidak dipakai program lain.

### 1.2 File yang harus Anda punya

1. **`MAX-HRMS-Portable.zip`** — file instalasi utama (±800 MB). Minta ke vendor/penjual.
2. **Kode aktivasi lisensi** (`MHMR-XXXX-...`) — **opsional saat install**, bisa diaktifkan nanti. Lihat bagian [2](#2-memahami-lisensi--trial-30-hari).
3. **Koneksi internet** — untuk aktivasi lisensi & akses dari luar (opsional).

### 1.3 Hal yang TIDAK perlu disiapkan

- ❌ Tidak perlu install Python, PostgreSQL, atau database lain — semua sudah embedded di dalam zip.
- ❌ Tidak perlu install web server / IIS / XAMPP.
- ❌ Tidak perlu keahlian teknis — cukup double-click file `.bat`.

### 1.4 Pilih lokasi instalasi

Extract zip ke folder permanen, misal:

```
C:\MAX-HRMS\
```

> ⚠️ **PENTING:** Setelah di-extract, **jangan pindahkan/hapus** folder `python\`, `postgres\`, `deps\`, `app\`. Folder `data\` berisi database — ini yang harus di-backup.

---

## 2. Memahami lisensi & trial 30 hari

MAX HRMS memakai **lisensi offline Ed25519** — tidak perlu koneksi internet untuk verifikasi, dan key terikat ke komputer tempat diinstall.

### 2.1 Masa trial

- Setelah install, aplikasi berjalan dalam mode **TRIAL = 30 hari** (dihitung dari tanggal install pertama).
- Selama trial, muncul **banner peringatan kuning** di atas halaman — tanda normal, bukan error.
- Setelah 30 hari tanpa aktivasi, aplikasi masuk mode terbatas — **aktivasi sebelum habis**.

### 2.2 Dua cara aktivasi

| Cara | Kapan dipakai |
|---|---|
| **Kode aktivasi** (`MHMR-XXXX-...`) | Customer sudah punya key dari vendor → paste di halaman aktivasi |
| **File `.lic`** | Vendor kirim file → upload di halaman aktivasi |

### 2.3 Alur aktivasi (penting — ikuti urutannya)

Lisensi **terikat ke komputer** (`install_id` + `machine_fp`). Jadi urutannya:

```
[Customer] install aplikasi
      ↓
[Customer] buka http://localhost:8001/license/
      ↓
Halaman menampilkan 2 kode:
   • ID Mesin   (install_id)
   • Fingerprint (machine_fp)
      ↓
[Customer] kirim 2 kode itu ke VENDOR (WA/email)
      ↓
[Vendor] generate key di aplikasi maxhrms-vendor
      ↓
[Vendor] kirim kode MHMR-XXXX-... ke customer
      ↓
[Customer] paste kode di halaman aktivasi → Aktif
```

> 💡 **Tips:** Install dulu, ambil `install_id` + `machine_fp`, baru minta key ke vendor. Key tidak bisa dipakai di komputer lain — jadi harus sesuai ID Mesin komputer customer.

### 2.4 Untuk VENDOR — generate key

Vendor memakai aplikasi terpisah **`maxhrms-vendor`** (bukan bagian HRMS):

1. Simpan data client (nama perusahaan, kontak) di aplikasi vendor.
2. Input `install_id` + `machine_fp` dari customer.
3. Pilih jenis lisensi: **perpetual / subscription / trial-key**, edition **standard / pro**.
4. Generate → dapat kode `MHMR-XXXX-...` atau file `.lic` → kirim ke customer.

> Vendor app butuh private key di `~/.config/maxhrms/license_private_key.pem`. Jalankan via `./maxhrms-vendor.sh`.

---

## 3. Langkah instalasi

### 3.1 Extract zip

1. Klik kanan `MAX-HRMS-Portable.zip` → **Extract All** → pilih lokasi (misal `C:\MAX-HRMS`).
2. Tunggu sampai selesai — ada ±50.000 file, bisa 2-5 menit.
3. Buka folder hasil extract — isinya seperti ini:

```
MAX-HRMS\
├── setup.bat          ← JALANKAN INI PERTAMA
├── start.bat          ← jalankan app (jika autostart mati)
├── stop.bat           ← hentikan app
├── install-service.bat← install sbg Windows Service
├── enable-lan.bat     ← aktifkan akses LAN (otomatis saat setup)
├── share-internet.bat ← bagikan via link publik internet
├── python\            ← Python embedded (JANGAN DIHAPUS)
├── postgres\          ← PostgreSQL embedded (OPSIONAL)
├── tools\             ← cloudflared.exe (untuk share-internet)
├── deps\              ← library Python
└── app\               ← source code MAX HRMS + media (APK mobile)
```

### 3.2 Jalankan setup.bat

1. **Double-click `setup.bat`**.
2. Jika muncul peringatan administrator (UAC) → klik **Yes**.
3. Pilih database:

   ```
   Database engine [Enter=SQLite ringan / ketik 'pg' untuk PostgreSQL]:
   ```

   - **Tekan ENTER** (SQLite) — untuk kebanyakan kasus. Ringan, tanpa service database, cocok 1 PC / tim kecil.
   - Ketik `pg` + ENTER — hanya jika butuh PostgreSQL (multi-user besar / data besar).

4. Setup berjalan 1-3 menit (migrasi database + collectstatic). Tunggu sampai muncul **`Setup complete!`**.
5. Setup menanyakan **mode jalan** (lihat bagian [7](#7-mode-jalan-aplikasi)) — pilih sesuai kebutuhan.

> ⚠️ **Jika `app\.env` sudah ada**, setup akan menolak dengan pesan *"setup was already run"*. Untuk reinstall bersih: hapus `app\.env` dan folder `data\` dulu.

### 3.3 Verifikasi install berhasil

Buka browser → `http://localhost:8001` → akan redirect ke halaman **login**.

- Login pertama → buat akun admin (password awal ada di `app\.env` → `DB_INIT_PASSWORD`).
- Atau ikuti wizard setup awal yang muncul.

---

## 4. Setelah instalasi — akses aplikasi

Aplikasi bisa diakses dari beberapa perangkat:

| Dari mana | URL | Catatan |
|---|---|---|
| Komputer yang sama | `http://localhost:8001` | Langsung bisa |
| HP/PC lain satu WiFi (LAN) | `http://<IP-KOMPUTER>:8001` | Otomatis aktif setelah setup |
| Internet mana pun | URL dari `share-internet.bat` | Sementara, lihat bawah |

### 4.1 Akses LAN (otomatis)

`setup.bat` otomatis menjalankan `enable-lan.bat` → firewall rule dibuat + `ALLOWED_HOSTS` diisi IP komputer. Cari IP komputer dengan `ipconfig` (lihat **IPv4 Address**), lalu dari perangkat lain buka `http://<IP-itu>:8001`.

### 4.2 Akses internet (link publik sementara)

Double-click **`share-internet.bat`** saat app jalan → muncul URL HTTPS publik (`https://xxx.trycloudflare.com`) yang otomatis disalin ke clipboard → bagikan ke siapa pun.

> ⚠️ Link **sementara** — berubah tiap `share-internet.bat` dijalankan, mati saat window ditutup. Untuk alamat permanen (`https://hrm.perusahaan.com`) butuh domain + akun Cloudflare — hubungi vendor.

### 4.3 Domain permanen via Cloudflare Tunnel (Zero Trust)

Untuk alamat **tetap** `https://hrms.domain.com` (auto-start service, tembus NAT/CGNAT, HTTPS otomatis) tanpa Cloudflare Access/OTP:

**Satu kali di browser (Zero Trust dashboard):**
1. Domain sudah aktif di Cloudflare (`dash.cloudflare.com` → Add site → ganti nameserver di registrar → tunggu Active).
2. Buka `one.dash.cloudflare.com` → **Networks → Tunnels → Add a tunnel** → **Cloudflared** → nama `maxhrms` → copy **token**.
3. Tab **Public Hostname** → Add: subdomain `hrms`, domain `perusahaan.com`, service `HTTP` → `localhost:8001` → Save (DNS CNAME otomatis).

**Di PC MAX HRMS:**
4. Double-click **`setup-domain.bat`** → setujui UAC → masukkan domain (`hrms.perusahaan.com`) + paste token → script otomatis install service `cloudflared` (auto-start SYSTEM) + daftarkan domain ke `.env`.
5. Restart app (`stop.bat` + `start.bat`) → buka **`https://hrms.perusahaan.com`**.

> Tanpa Access: login memakai akun MAX HRMS biasa — cukup kuatkan password. `setup-domain.bat` juga bisa dipakai ulang untuk ganti domain/token (auto-update service + `.env`).

---

## 5. File konfigurasi `.env`

Setiap instalasi punya file **`app\.env`** — digenerate otomatis oleh `setup.bat`. Ini "otak" konfigurasi aplikasi. **Kebanyakan user tidak perlu mengeditnya**, tapi pahami isinya supaya tidak bingung.

### 5.1 Lokasi & aturan main

- Lokasi: `<bundle>\app\.env` (contoh `C:\MAX-HRMS\app\.env`)
- Dibuat otomatis saat `setup.bat` — **JANGAN dihapus**. Kalau hilang, setup menganggap "already run" atau app gagal start.
- Setelah mengubah `.env` → **restart aplikasi** (`stop.bat` lalu `start.bat`, atau restart service).

> 🕐 **Auto-sync waktu & timezone (bawaan aktif):** Setiap app start, `serve.py` mengecek jam sistem ke sumber waktu internet (HTTPS/NTP). Kalau selisih > `TIME_SYNC_THRESHOLD` detik, jam Windows otomatis dikoreksi — penting untuk komputer dengan **baterai CMOS/Bios lemah** yang bikin jam reset/drift (merusak absensi, lisensi, log). Timezone Windows juga disamakan dengan `TIME_ZONE` (`Asia/Jakarta`). Pengecekan berulang tiap 30 menit via watchdog. Matikan dengan `SYNC_SYSTEM_TIME=0` / `SYNC_TIMEZONE=0` di `.env` jika komputer offline total.

### 5.2 Isi `.env` yang penting

```ini
SECRET_KEY=...              # acak, auto-generate — JANGAN diubah/dibagikan
DEBUG=False                 # production mode
ALLOWED_HOSTS=localhost,127.0.0.1,<IP-LAN>,<hostname>,.trycloudflare.com
CSRF_TRUSTED_ORIGINS=http://localhost:8001,...,https://*.trycloudflare.com
TIME_ZONE=Asia/Jakarta      # default Indonesia
LANGUAGE_CODE=id            # Bahasa Indonesia
SYNC_SYSTEM_TIME=1          # auto-sync jam sistem saat app start
SYNC_TIMEZONE=1             # auto-sync timezone Windows
TIME_SYNC_THRESHOLD=120     # toleransi selisih jam (detik) sebelum resync
DB_INIT_PASSWORD=...        # password admin awal — JANGAN dibagikan
PORT=8001                   # port aplikasi
LICENSE_DIR=...\data\license  # lokasi state lisensi

# SQLite mode (default):
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=...\data\maxhrms.sqlite3

# ATAU PostgreSQL mode (jika pilih 'pg' saat setup):
DATABASE_URL=postgres://postgres@localhost:5433/maxhrms
```

### 5.3 Kapan & cara edit `.env`

| Keinginan | Field yang diubah | Cara |
|---|---|---|
| Ganti port (8001 bentrok) | `PORT=8001` → `PORT=8002` | Edit angka, restart app |
| Tambah domain/IP khusus | `ALLOWED_HOSTS` | Tambah di akhir koma, restart app |
| Akses HTTPS tunnel | `CSRF_TRUSTED_ORIGINS` | Sudah otomatis include `*.trycloudflare.com` |
| Ganti password admin awal | `DB_INIT_PASSWORD` | Hanya berlaku sebelum admin dibuat |
| Matikan auto-sync jam | `SYNC_SYSTEM_TIME=1` → `0` | Untuk komputer offline total |
| Matikan auto-sync timezone | `SYNC_TIMEZONE=1` → `0` | Jarang perlu diubah |
| Ubah toleransi jam | `TIME_SYNC_THRESHOLD=120` | Detik selisih sebelum resync |

> ⚠️ **Jangan edit manual** `ALLOWED_HOSTS`/`CSRF_TRUSTED_ORIGINS` untuk akses LAN — `enable-lan.bat`/`serve.py` sudah auto-refresh tiap start. Edit manual hanya untuk kasus khusus, dan selalu backup `.env` dulu.
>
> 🔒 **Jangan bagikan** `SECRET_KEY` dan `DB_INIT_PASSWORD` — ini kredensial internal.

---

## 6. Aktivasi lisensi penuh

Setelah install & trial berjalan, aktivasi sebelum 30 hari habis:

1. Buka `http://localhost:8001/license/` (atau dari Settings → License).
2. Catat **ID Mesin** dan **Fingerprint** yang tampil.
3. Kirim ke vendor → terima kode `MHMR-XXXX-...`.
4. Paste kode di halaman aktivasi → **Aktifkan**.
5. Banner trial kuning hilang → lisensi aktif.

> Jika pindah komputer / ganti hardware → `hardware_changed` warning muncul → minta vendor **re-issue key** untuk ID Mesin baru.

---

## 7. Mode jalan aplikasi

Pilih saat `setup.bat` (atau ubah nanti):

| Mode | Cara kerja | Cocok untuk |
|---|---|---|
| **[S] Service** ⭐ | Jalan otomatis saat Windows BOOT (sebelum login), auto-restart jika crash, sebagai SYSTEM | **Produksi — disarankan** |
| **[L] Autostart login** | Jalan setelah user login Windows | Penggunaan ringan, tanpa admin |
| **[N] Manual** | Jalankan `start.bat` setiap hari | Testing / sesekali pakai |

**Perintah terkait:**
- `install-service.bat` — pasang service mode (Run as admin)
- `uninstall-service.bat` — hapus service
- `autostart-on.bat` / `autostart-off.bat` — toggle autostart login
- `stop.bat` — hentikan app total (aman, data tidak hilang)
- `start.bat` — jalankan app manual

---

## 8. Backup & restore

**Yang harus di-backup:** folder `data\` (isi database SQLite + state lisensi).

- **SQLite mode:** backup = copy folder `data\`.
- **PostgreSQL mode:** backup via `pg_dump` atau copy folder `data\postgres\`.

> 💾 Backup rutin ke eksternal (flashdisk/cloud) — jangan andalkan satu disk.

---

## 9. Troubleshooting umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| `setup was already run` | `app\.env` sudah ada | Hapus `app\.env` + `data\`, ulangi setup |
| Port 8001 bentrok | Program lain pakai 8001 | Matikan program itu, atau ganti `PORT` di `.env` |
| `ALLOWED_HOSTED` error (400) | Akses via IP/host yang tidak didaftarkan | Jalankan `enable-lan.bat` ulang, atau restart app (auto-refresh) |
| Login gagal setelah install | Password salah | Cek `DB_INIT_PASSWORD` di `app\.env` |
| Banner trial muncul terus | Belum aktivasi | Aktivasi key, atau normal selama trial 30 hari |
| `share-internet` tidak muncul URL | Tidak ada internet / cloudflared gagal | Cek koneksi internet, coba lagi |
| App tidak bisa diakses dari HP | Firewall / ALLOWED_HOSTS | Pastikan `enable-lan.bat` sudah jalan, HP satu WiFi |

---

## Ringkasan cepat (cheat sheet)

```
PERSIAPAN:  Windows 10/11 + 4GB RAM + 3GB disk + file zip + (opsional) key lisensi
INSTALL:    extract zip → double-click setup.bat → ENTER (SQLite) → pilih mode
AKSES:      localhost:8001 (PC ini) | http://IP:8001 (LAN) | share-internet.bat (publik)
LISENSI:    trial 30 hari → kirim ID Mesin+Fingerprint ke vendor → paste key MHMR-...
SERVICE:    install-service.bat untuk auto-start saat boot (produksi)
BACKUP:     copy folder data\
```

---

*Dokumen ini untuk MAX HRMS portable Windows bundle. Versi: 2.1.x*
