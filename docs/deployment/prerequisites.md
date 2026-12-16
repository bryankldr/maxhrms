# Prasyarat

## Server (Linux — direkomendasikan untuk produksi)

| Resource | Development | Production kecil (<50 user) | Production menengah (50–500 user) |
|---|---|---|---|
| CPU | 2 core | 2–4 core | 4+ core |
| RAM | 4 GB | 4–8 GB | 8+ GB |
| Disk | 10 GB | 20 GB+ | 50 GB+ (media bisa besar) |
| OS | Ubuntu 22.04+ / Debian 12+ | sama | sama |

## Software yang dibutuhkan

| Software | Versi min. | Cek |
|---|---|---|
| Docker Engine | 24.0+ | `docker --version` |
| Docker Compose | **v2.24+** (plugin `docker compose`) | `docker compose version` |
| Git | 2.30+ | `git --version` |
| Node.js | 20+ (opsional) | `node --version` — hanya untuk build docs site (`npm run docs:build`) |

> Docker Compose **V2.24+ wajib** — `docker-compose.prod.yml` memakai merge `!override`/`!reset`.
>
> **Windows tanpa Docker:** portable bundle (`MAX-HRMS-Portable.zip`) butuh **nol instalasi** — Python, PostgreSQL, dan dependencies sudah embedded. Lihat [windows.md](windows.md).

## Port yang dipakai

| Port | Service | Keterangan |
|---|---|---|
| 80 | nginx (prod) | HTTP publik |
| 443 | reverse proxy eksternal | HTTPS (jika pakai SSL di luar container) |
| 8000 | web | Dev: publik. Prod: hanya `127.0.0.1` (localhost) |
| 8080 | docs (dev) | VitePress docs site — opsional, service `docs` di compose |
| 5432 | db | Internal container network — tidak diekspos |
| 6379 | redis | Internal container network — tidak diekspos |

## Firewall

Minimum buka ke publik: **80** (dan **443** jika HTTPS). Port 8000 tidak perlu dibuka ke internet — nginx yang melayaninya.

```bash
# Contoh ufw
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

## Untuk instalasi non-Docker (native)

- Python **3.12 atau 3.13** (Linux juga bisa 3.14; Windows: hindari 3.14 — lihat catatan di `requirements.txt` issue #947)
- pip ≥ 21.3
- PostgreSQL 16+ (atau biarkan SQLite untuk dev)
- Redis 7+ (opsional)
- Akses `start.sh` butuh bash (Linux/macOS/Git Bash di Windows)
- **systemd** (opsional, Linux) — untuk auto-start + auto-restart via `sudo ./deploy/install-service.sh`
- **Node.js 20+** (opsional) — untuk build docs site (`npm run docs:build` → disajikan di `/docs/`)
