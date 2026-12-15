# Backup & Restore

## Apa yang harus dibackup

| Data | Volume/ Lokasi | Prioritas | Metode |
|---|---|---|---|
| Database PostgreSQL | `maxhrms_postgres_data` | **Kritis** | `pg_dump` |
| File upload user | `maxhrms_media` | **Kritis** | copy volume |
| `.env` | repo root (di server) | **Kritis** | copy manual — berisi secrets |
| Static files | `maxhrms_staticfiles` | Rendah | regenerable via collectstatic |
| Redis | `maxhrms_redis_data` | Rendah | cache — tidak perlu |

## Backup database (pg_dump — direkomendasikan)

```bash
# Dump dari container db yang sedang jalan
docker compose exec db pg_dump -U maxhrms_user -d maxhrms_db | gzip > backup_$(date +%Y%m%d_%H%M).sql.gz

# Restore
zcat backup_20261215_1200.sql.gz | docker compose exec -T db psql -U maxhrms_user -d maxhrms_db
```

> Ganti `maxhrms_user`/`maxhrms_db` dengan kredensial `.env` produksi Anda.

## Backup via volume copy (alternatif — butuh downtime konsisten)

```bash
# Stop app dulu agar tidak ada tulisan saat copy
docker compose stop web scheduler

docker run --rm -v maxhrms_postgres_data:/data -v $(pwd)/backup:/backup alpine \
    tar czf /backup/pgdata_$(date +%Y%m%d).tar.gz -C /data .

docker run --rm -v maxhrms_media:/data -v $(pwd)/backup:/backup alpine \
    tar czf /backup/media_$(date +%Y%m%d).tar.gz -C /data .
```

## Backup `.env`

```bash
cp .env backup_env_$(date +%Y%m%d).env && chmod 600 backup_env_$(date +%Y%m%d).env
```

Simpan di lokasi terpisah dari server (object storage, server lain). `.env` berisi SECRET_KEY + password DB — perlakukan sebagai secret.

## Jadwal otomatis (cron)

```bash
# /etc/cron.d/maxhrms-backup — tiap hari 02:00
0 2 * * * root cd /path/ke/maxhrms && docker compose exec -T db pg_dump -U maxhrms_user -d maxhrms_db | gzip > /backup/maxhrms_$(date +\%Y\%m\%d).sql.gz && docker run --rm -v maxhrms_media:/data -v /backup:/backup alpine tar czf /backup/media_$(date +\%Y\%m\%d).tar.gz -C /data .
```

## Restore prosedur

1. **Stop app:** `docker compose -f docker-compose.yml -f docker-compose.prod.yml stop web scheduler`
2. **Restore DB:** `zcat backup.sql.gz | docker compose exec -T db psql -U maxhrms_user -d maxhrms_db`
   - Atau restore ke DB kosong: drop + recreate database dulu.
3. **Restore media:**
   ```bash
   docker run --rm -v maxhrms_media:/data -v $(pwd)/backup:/backup alpine \
       tar xzf /backup/media_YYYYMMDD.tar.gz -C /data
   ```
4. **Start app:** `docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d`
5. **Verifikasi:** login, cek data karyawan, file upload.

## Uji restore berkala

Backup yang tidak pernah diuji = tidak ada backup. Lakukan restore-drill minimal bulanan ke environment staging.

## Catatan migrasi

- Backup DB **sebelum** setiap upgrade (lihat upgrading.md).
- File migrasi Django ada di repo — `migrate` jalan otomatis saat container start; tidak perlu backup file migrasi.
- `SECRET_KEY` lama harus sama dengan yang dipakai saat data dienkripsi/session — jika `.env` hilang dan SECRET_KEY berubah, session lama invalid (user login ulang) dan data terenkripsi tertentu bisa tidak terbaca. Simpan `.env` baik-baik.
