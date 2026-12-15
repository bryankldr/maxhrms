# Nginx & HTTPS/SSL

MAX HRMS sudah menyertakan service `nginx` di production stack yang listen di port 80 dan mem-proxy ke `web:8000` (konfigurasi: `docker/nginx.conf`).

## Opsi A — Pakai nginx bawaan (HTTP saja)

Cocok untuk deployment internal/LAN atau jika HTTPS dipasang di depan oleh proxy lain.

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d
```

Nginx serve:
- `/static/` langsung dari volume `staticfiles` (read-only)
- `/media/` di-proxy ke Django (proteksi auth — jangan diubah jadi serve langsung)
- sisanya → `web:8000`

## Opsi B — HTTPS dengan reverse proxy eksternal (direkomendasikan)

Letakkan reverse proxy (nginx host, Caddy, Traefik, atau cloud LB) di depan stack:

```
Internet → :443 reverse proxy (TLS) → :80 nginx container → web:8000
```

Langkah:

1. Pastikan `ALLOWED_HOSTS` dan `CSRF_TRUSTED_ORIGINS` di `.env` memakai domain HTTPS:
   ```env
   ALLOWED_HOSTS=hrma.example.com
   CSRF_TRUSTED_ORIGINS=https://hrma.example.com
   ```
2. Set `SECURE_SSL_REDIRECT=True` dan `SECURE_HSTS_SECONDS=31536000` di `.env` (setelah HTTPS stabil).
3. Set `HORILLA_TRUSTED_PROXIES` ke IP/CIDR proxy eksternal jika proxy menambahkan X-Forwarded-For — nginx container default-nya `nginx` (service internal).
4. Contoh Caddy (paling simpel, auto-HTTPS):
   ```
   hrma.example.com {
       reverse_proxy localhost:80
   }
   ```
5. Atau nginx host dengan certbot:
   ```bash
   sudo certbot --nginx -d hrma.example.com
   ```

## Rate limiting login

`docker/nginx.conf` sudah punya rate limit `horilla_login` zone (5 req/menit + burst 10) untuk endpoint login — aktif otomatis di production.

## Catatan

- Jangan expose port 8000 ke internet — selalu lewat nginx/proxy (rate limit, security headers, blok `/metrics/` ada di nginx.conf).
- Jika mengganti `docker/nginx.conf`, ingat: `/media/` **harus tetap proxy ke Django**, bukan alias ke filesystem — media punya proteksi auth.
- Websocket/realtime (jika ada fitur yang butuh) — cek `docker/nginx.conf` untuk location `/ws/` atau hubungi dokumentasi channel layer.
