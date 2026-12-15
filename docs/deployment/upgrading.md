# Upgrading MAX HRMS

## Sebelum upgrade

1. **Backup dulu** — database + media + `.env` (lihat [database-backup.md](database-backup.md)). Upgrade tidak bisa di-undo tanpa backup.
2. Baca [CHANGELOG.md](https://github.com/bryankldr/maxhrms/blob/main/CHANGELOG.md) untuk versi yang dilewati — perhatikan breaking changes & migrasi manual.
3. Catat versi saat ini: `git -C /path/maxhrms describe --tags` atau cek `horilla/__version__.py`.

## Upgrade via Docker Compose (cara utama)

Karena prod overlay **tidak bind-mount source**, kode ada di image — update = pull + rebuild:

```bash
cd /path/ke/maxhrms
git pull                                   # ambil kode terbaru
docker compose -f docker-compose.yml -f docker-compose.prod.yml build web scheduler
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

Migrasi database + compilemessages + collectstatic **jalan otomatis** saat container `web` start (entrypoint). Tunggu healthcheck hijau:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml ps
docker compose -f docker-compose.yml -f docker-compose.prod.yml logs -f web
```

## Upgrade dari source (non-Docker)

```bash
git pull
pip install -r requirements.txt
python manage.py migrate
python manage.py compilemessages
python manage.py collectstatic --noinput
# restart web server + scheduler
```

Atau pakai `./start.sh` yang menjalankan ketiganya otomatis sebelum command.

## Setelah upgrade — verifikasi

- [ ] Login berhasil
- [ ] Halaman utama & dashboard load
- [ ] Modul yang dipakai aktif (attendance, payroll, dst.)
- [ ] File upload lama masih bisa dibuka (media volume tidak berubah)
- [ ] Scheduler jalan: `docker compose ... logs scheduler | tail`
- [ ] Notifikasi/email test (jika SMTP dikonfigurasi)

## Rollback

Jika upgrade gagal:

```bash
git checkout <tag/commit-sebelumnya>
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```

Lalu restore DB dari backup jika migrasi sudah sempat jalan (migrasi tidak selalu reversible).

## Catatan khusus

- **Jangan** `docker compose down -v` saat upgrade — itu menghapus `postgres_data` & `media`!
- Volume `staticfiles`/`media`/`postgres_data`/`redis_data` persist antar rebuild — aman.
- Jika `.env` berubah (variabel baru), update file di server lalu `up -d` ulang.
- Perubahan permission/role baru butuh `migrate` — sudah otomatis via entrypoint.
