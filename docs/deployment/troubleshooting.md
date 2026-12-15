# Troubleshooting

## Container & startup

| Gejala | Penyebab umum | Solusi |
|---|---|---|
| `web` unhealthy lama | First boot migrasi ±5–10 menit | Tunggu; `start_period` healthcheck = 10m. Cek `logs web` untuk progress migrate |
| `scheduler` restart-loop | Jobs error atau DB belum ready | Cek `logs scheduler`; pastikan `db` healthy dulu |
| `depends_on` gagal | db/redis unhealthy | `docker compose logs db` — cek password/postgres init |
| Port 8000/80 sudah dipakai | App lain listen | Ubah mapping port di compose atau stop app lain |
| `manifest.json`/static 404 | collectstatic belum jalan | Biasanya otomatis; manual: `docker compose exec web python manage.py collectstatic --noinput` |

## Database

| Gejala | Penyebab | Solusi |
|---|---|---|
| `password authentication failed` | `DATABASE_URL` ≠ `POSTGRES_PASSWORD` | Samakan ketiganya: `DATABASE_URL`, `POSTGRES_PASSWORD`, password di URL |
| `database "maxhrms_db" does not exist` | POSTGRES_DB beda | Samakan `POSTGRES_DB` dengan nama di `DATABASE_URL` |
| Data "hilang" setelah `down -v` | Volume terhapus | Restore dari backup — `down -v` menghapus `postgres_data` |
| Migrasi error saat boot | Downgrade/skip versi | Cek CHANGELOG; restore DB backup versi sebelumnya |
| `relation does not exist` | migrate belum selesai | Tunggu web healthy; atau `docker compose exec web python manage.py migrate` |

## Aplikasi

| Gejala | Penyebab | Solusi |
|---|---|---|
| 500 error semua halaman | `SECRET_KEY` kosong/invalid, atau `DEBUG` salah | Cek `.env`; entrypoint auto-generate SECRET_KEY jika kosong (tersimpan di `media/.generated_secret_key`) |
| Static/CSS 404 | collectstatic/media volume | `docker compose exec web python manage.py collectstatic --noinput --clear` |
| Login lambat/lockout | Rate limit nginx (5 req/m) | Normal saat brute-force; tunggu atau whitelist IP |
| Email tidak terkirim | SMTP config | Settings → Email; cek kredensial SMTP |
| Laporan/error aneh | Cache Redis stale | `docker compose restart redis` atau flush: `docker compose exec redis redis-cli -a <pass> FLUSHDB` |
| Scheduler jobs tidak jalan | `run_scheduler` mati | `docker compose ps` — pastikan service `scheduler` running (tepat 1 replica) |

## Perintah diagnostik

```bash
# Status & health
docker compose -f docker-compose.yml -f docker-compose.prod.yml ps
docker compose -f docker-compose.yml -f docker-compose.prod.yml logs --tail=100 web

# Cek env yang dibaca container
docker compose exec web env | grep -E "DEBUG|DATABASE_URL|ALLOWED"

# Django checks
docker compose exec web python manage.py check
docker compose exec web python manage.py showmigrations | grep -c "\[ \]"   # migrasi belum jalan

# Resource usage
docker stats
```

## Masih stuck?

- [docker/README.md](https://github.com/bryankldr/maxhrms/blob/main/docker/README.md) — troubleshooting Docker lengkap
- [SECURITY.md](https://github.com/bryankldr/maxhrms/blob/main/SECURITY.md) — security policy
- GitHub Issues: https://github.com/bryankldr/maxhrms/issues
