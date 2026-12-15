# MAX HRMS MCP Server

MCP (Model Context Protocol) server yang mengekspos seluruh REST API MAX HRMS
(Horilla) sebagai MCP tools — untuk dihubungkan ke Hermes Agent atau MCP client
lainnya.

## Arsitektur

```
Hermes Agent ──MCP (Streamable HTTP)──> mcp_server (FastMCP, port 8765)
                                              │
                                              │ HTTPS + JWT
                                              ▼
                                    Horilla backend /api/v1/*
                                    (335+ endpoint, JWT auth)
```

- **Transport**: Streamable HTTP — Hermes connect ke `http://<host>:8765/mcp`
- **Auth ke backend**: JWT milik service account `mcp-agent` (superuser,
  tenant-wide, tanpa employee record)
- **Tools**: 351 total —
  - `hr_ping` — health check (auth + API reachability)
  - `hr_endpoints` — daftar endpoint; filter cepat dengan `query="employee"`
  - `hr_request` — call endpoint arbitrer (method + path + params + body)
  - 348 named tools `hr_<app>_<resource>_<action>` — satu per URL shape,
    dengan override `method=` untuk endpoint multi-verb

Semua tool mengembalikan `{status, ok, body}` — cek `ok` sebelum memakai data.
Error selalu terstruktur (bukan exception), jadi agent tidak pernah crash.

## Ketahanan (hardening)

- **JWT auto-refresh + rotasi persist**: access token 60 mnt di-refresh
  otomatis; refresh token dirotasi backend ditulis kembali ke `.env`.
  Pada 401, token di-force refresh (bukan no-op) — tidak ada lockout.
- **Retry**: 2x attempt untuk timeout/transport error dengan backoff.
- **Error terstruktur**: network error, auth gagal, method salah, path
  param hilang, dan HTTP non-JSON semuanya return dict `{status, ok, body}`.
- **Validasi method**: named tool menolak verb di luar `methods` endpoint;
  `hr_request` hanya menerima GET/POST/PUT/PATCH/DELETE.
- **Response non-JSON** (404/500 HTML Django) dipotong jadi excerpt 500 char
  agar payload tool tetap kecil.

## Setup

```bash
cd mcp_server
python3 -m venv venv
venv/bin/pip install -r requirements.txt
cp .env.example .env   # lalu isi HRM_AGENT_REFRESH_TOKEN
```

Jalankan:

```bash
PYTHONPATH=. venv/bin/python run.py
# atau
venv/bin/python -m hrm_mcp.server   # via run.py
```

Server listen di `MCP_HOST:MCP_PORT` (default `0.0.0.0:8765`), endpoint MCP di
`http://<host>:8765/mcp`.

## Agent token

Token refresh untuk `mcp-agent` disimpan di `.env` → `HRM_AGENT_REFRESH_TOKEN`.

**Penting**: backend mengaktifkan `ROTATE_REFRESH_TOKENS` +
`BLACKLIST_AFTER_ROTATION` — setiap refresh mengeluarkan token baru dan
me-blacklist yang lama. Server ini menulis token hasil rotasi kembali ke `.env`
secara **atomik** (tempfile + rename), jadi jangan edit `.env` saat server
berjalan.

### Stabilitas token (audit)

- **Hanya server yang boleh mengonsumsi token ini** — jangan pernah hit
  `/api/v1/auth/refresh/` manual dengan token dari `.env`, itu akan
  me-blacklist rantai dan memutus server.
- **Cross-process safe**: refresh dilindungi `fcntl` lockfile — dua instance
  server tidak bisa consume token yang sama.
- **Self-heal**: jika refresh ditolak (token sudah dirotasi proses lain),
  client reload `.env` dan retry dengan token terbaru secara otomatis.
- **Diagnostik**: `hr_ping` melaporkan `refresh_days_remaining`,
  `refresh_expires_at`, dan `last_refresh_error` — cek ini untuk monitoring.
- Refresh token berlaku **30 hari**. `hr_ping` memperingatkan via
  `refresh_days_remaining` — regenerate sebelum habis.

### Regenerate token (jika expired/blacklist total)

```bash
cd ..   # repo backend
venv/bin/python manage.py shell -c "
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
u = get_user_model().objects.get(username='mcp-agent')
print(RefreshToken.for_user(u))
"
# paste hasilnya ke mcp_server/.env → HRM_AGENT_REFRESH_TOKEN
# lalu restart MCP server
```

Catatan: meregenerate token langsung meng-invalidasi rantai lama — aman
selama server di-restart setelah `.env` diperbarui.

## Konfigurasi Hermes Agent

Tambahkan MCP server di konfigurasi Hermes (contoh format stdio/HTTP tergantung
client):

```json
{
  "mcpServers": {
    "max-hrms": {
      "url": "http://<server-ip>:8765/mcp"
    }
  }
}
```

## Catatan keamanan

- `mcp-agent` adalah **superuser** → token ini = akses penuh ke semua data HR
  (semua company, payroll, dsb). Simpan `.env` seperti password.
- Endpoint MCP tidak punya auth sendiri — batasi exposure via firewall/network
  atau tambahkan auth layer (mis. reverse proxy dengan token) jika server
  diekspos ke jaringan tidak tepercaya.
- Untuk akses terbatas per-company, buat user non-superuser dengan
  `EmployeeWorkInformation.company` terisi — tapi saat ini `mcp-agent`
  sengaja superuser agar semua tools berfungsi tenant-wide.

## Regenerasi catalog

`hrm_mcp/catalog.py` digenerate dari `horilla_api/api_urls/*/urls.py`
(348 URL shapes — 343 resolver entries + 5 asset collection/detail split).
Trailing-slash tiap path mengikuti pattern Django asli (52 path tanpa
trailing slash). Jika API backend berubah, regenerate dengan enumerate ulang
URL resolver Django dan update `ENDPOINTS`.
