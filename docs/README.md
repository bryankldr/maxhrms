# MAX HRMS Documentation

Dokumentasi MAX HRMS — panduan pengguna resmi (vendored dari [horilla/horilla-docs](https://github.com/horilla/horilla-docs), branch `2.0`) + panduan deployment khusus MAX HRMS.

## Panduan Pengguna (resmi, English)

Vendored dari upstream — mencakup semua modul HR v2.0:

| Modul | Path |
|---|---|
| Getting Started | [hr/functional/v2/getting-started/](hr/functional/v2/getting-started) |
| Dashboard | [hr/functional/v2/dashboard/](hr/functional/v2/dashboard) |
| Employee | [hr/functional/v2/employee/](hr/functional/v2/employee) |
| Attendance | [hr/functional/v2/attendance/](hr/functional/v2/attendance) |
| Leave | [hr/functional/v2/leave/](hr/functional/v2/leave/) |
| Payroll | [hr/functional/v2/payroll/](hr/functional/v2/payroll) |
| Recruitment | [hr/functional/v2/recruitment/](hr/functional/v2/recruitment) |
| Onboarding | [hr/functional/v2/onboarding/](hr/functional/v2/onboarding) |
| Offboarding | [hr/functional/v2/offboarding/](hr/functional/v2/offboarding) |
| Surveys | [hr/functional/v2/surveys/](hr/functional/v2/surveys) |
| Performance | [hr/functional/v2/performance/](hr/functional/v2/performance) |
| Project | [hr/functional/v2/project/](hr/functional/v2/project) |
| Assets | [hr/functional/v2/asset/](hr/functional/v2/asset) |
| Helpdesk | [hr/functional/v2/helpdesk/](hr/functional/v2/helpdesk) |
| Reports | [hr/functional/v2/report/](hr/functional/v2/report) |
| Settings | [hr/functional/v2/settings/](hr/functional/v2/settings) |

Versi online: https://docs.horilla.com/technical/v2.0/

### Versi Bahasa Indonesia

Terjemahan lengkap user guide (155 file): [hr-id/functional/v2/](hr-id/functional/v2/) — index di [hr-id/functional/v2/index.md](hr-id/functional/v2/), sidebar di `sidebar.json5`. Gambar/media memakai symlink ke versi English.

## Dokumentasi Teknis (resmi, English)

Vendored dari upstream — API, deployment, generic views, integrasi:

[hr/technical/v2.0/doc/](hr/technical/v2.0/) — sub-folder: `api/`, `deployment/`, `generic/`, `integrations/`

## Deployment MAX HRMS (kustom, Bahasa Indonesia)

Panduan deploy & operasional khusus stack MAX HRMS (compose project `maxhrms`, `.env` dual-mode, production overlay):

| Dokumen | Isi |
|---|---|
| [deployment/overview.md](deployment/overview.md) | Arsitektur, service, port, alur request |
| [deployment/prerequisites.md](deployment/prerequisites.md) | Kebutuhan server & software |
| [deployment/quickstart.md](deployment/quickstart.md) | Quick start Docker development |
| [deployment/production.md](deployment/production.md) | Konfigurasi `.env`, secrets, production overlay |
| [deployment/nginx-ssl.md](deployment/nginx-ssl.md) | Reverse proxy, HTTPS/SSL, domain |
| [deployment/database-backup.md](deployment/database-backup.md) | Backup & restore PostgreSQL, media |
| [deployment/upgrading.md](deployment/upgrading.md) | Prosedur upgrade versi |
| [deployment/security.md](deployment/security.md) | Hardening & security checklist |
| [deployment/troubleshooting.md](deployment/troubleshooting.md) | Masalah umum & solusi |
| [deployment/windows.md](deployment/windows.md) | Instalasi Windows 10 |

## Lainnya (dari upstream horilla-hr)

- [installation-intelligence.md](installation-intelligence.md) — telemetry/privacy report
- [terms/](https://github.com/horilla/horilla-hr/tree/2.0/docs/terms) — terms screen versions
- [images/](https://github.com/horilla/horilla-hr/tree/2.0/docs/images) — screenshot README

## Referensi cepat

- **Repo:** https://github.com/bryankldr/maxhrms
- **Install Windows:** [PANDUAN_INSTALL_WINDOWS.md](https://github.com/bryankldr/maxhrms/blob/main/PANDUAN_INSTALL_WINDOWS.md)
- **Docker detail:** [docker/README.md](https://github.com/bryankldr/maxhrms/blob/main/docker/README.md)
- **Env template:** [.env.dist](https://github.com/bryankldr/maxhrms/blob/main/.env.dist)
- **Compose dev:** [docker-compose.yml](https://github.com/bryankldr/maxhrms/blob/main/docker-compose.yml) · **prod:** [docker-compose.prod.yml](https://github.com/bryankldr/maxhrms/blob/main/docker-compose.prod.yml)
- **Security policy:** [SECURITY.md](https://github.com/bryankldr/maxhrms/blob/main/SECURITY.md)
- **Upstream docs source:** https://github.com/horilla/horilla-docs
