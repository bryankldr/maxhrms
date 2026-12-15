# Instalasi Windows 10

Panduan lengkap langkah-demi-langkah untuk Windows 10 ada di file terpisah:

👉 **[PANDUAN_INSTALL_WINDOWS.md](https://github.com/bryankldr/maxhrms/blob/main/PANDUAN_INSTALL_WINDOWS.md)**

## Ringkasan

**Docker tidak wajib.** Dua opsi:

| Opsi | Cocok untuk | Perintah utama |
|---|---|---|
| **A. Docker** | Dev & production | `docker compose up --build` |
| **B. Native** | Dev / pilot kecil | Python 3.12/3.13 + venv + `manage.py runserver` |

## Poin kritis Windows

- **Python 3.12 atau 3.13** — hindari 3.14 (package compiled seperti PyMuPDF gagal build, issue #947)
- `start.sh` adalah bash script → jalankan via **Git Bash**, atau pakai `python manage.py ...` langsung di PowerShell
- SQLite adalah default untuk dev (tanpa PostgreSQL/Redis)
- `10.0.2.2` di `ALLOWED_HOSTS` = host machine dari Android emulator

Detail lengkap: prerequisites, konfigurasi `.env`, troubleshooting Windows — semua ada di `PANDUAN_INSTALL_WINDOWS.md`.
