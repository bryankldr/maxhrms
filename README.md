# MAX HRMS

[![License: LGPL v2.1](https://img.shields.io/badge/License-LGPL%20v2.1-blue.svg)](https://www.gnu.org/licenses/lgpl-2.1)
[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Django](https://img.shields.io/badge/django-5.2-green.svg)](https://www.djangoproject.com/)

> **A comprehensive, free, and open-source Human Resource Management System (HRMS) designed to streamline HR operations and enhance organizational efficiency.**

MAX HRMS is a rebranded distribution of Horilla HRMS with Indonesian + English localization, `Asia/Jakarta` default timezone, multi-location branches with server-side geofencing, and a MAX-branded PWA/mobile experience.

## 🚀 Features

### Core HR Modules
- 👥 **Employee Management** - Centralized workforce data with LDAP integration
- 🎯 **Recruitment** - End-to-end hiring process from job posting to onboarding
- 📋 **Onboarding & Offboarding** - Structured workflows for employee lifecycle
- ⏰ **Attendance & Time Tracking** - Biometric integration, automated check-in/out, and multi-branch geofencing
- � **Multi-Location Branches** - Branch master data, per-employee branch assignment, attendance recorded per branch
- �🏖️ **Leave Management** - Policy enforcement, approvals, and balance tracking
- 💰 **Payroll** - Automated salary processing, tax calculations, and compliance
- 📊 **Performance Management** - Goal setting, reviews, and continuous feedback
- 🏢 **Asset Management** - Track and manage company resources
- 🎫 **Helpdesk** - Centralized HR support and ticketing system
- 🗂️ **Project Management** - Projects, tasks and timesheets
- 📄 **Documents** - Employee document requests and approvals
- 📈 **Dashboards & Reports** - Role-based dashboards, and reports you can export or schedule by email
- 📥 **Master Data Import** - Bring in employees, leave balances, assets and salary structures from spreadsheets

### Platform & Integrations
- 🔌 **REST API** - Token-based API used by the mobile app
- 📱 **Mobile App + PWA** - Flutter companion app and installable PWA with MAX HRMS branding
- ✉️ **Automations** - Email and in-app notifications sent when records are created, updated or deleted
- 🔗 **Integrations** - LDAP, Google Meet, Google Drive backup and WhatsApp
- 🧩 **Optional add-on apps** - Geofencing, Face Detection and Outlook (Microsoft 365) mail ship in the repository but are not enabled by default
- 🌐 **Localization** - English and Indonesian (`id`) UI; Indonesian is the default language

## ⚡ Quick Start

### Using Docker Compose (Recommended)

Requires **Docker Desktop** (Windows/macOS) or Docker Engine + Compose v2 (Linux). First boot applies the full migration set before the web server binds — a few minutes on an empty database.

```bash
# Clone the repository
git clone https://github.com/bryankldr/maxhrms.git
cd maxhrms

# Development stack (web + scheduler + PostgreSQL + Redis)
docker compose up --build

# Access the application
open http://localhost:8000
```

The Compose project is named `maxhrms`; PostgreSQL and Redis credentials default to `maxhrms_user` / `maxhrms_pass` for local development.

#### Production

```bash
cp .env.dist .env   # set strong SECRET_KEY, passwords, ALLOWED_HOSTS, CSRF_TRUSTED_ORIGINS
docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d
```

Nginx serves the app on port 80. Full Docker guide: [docker/README.md](docker/README.md)

### Manual Installation

Requires **Python 3.12 or 3.13** (3.14 works on Linux; on Windows prefer 3.12/3.13 — some compiled packages lack wheels there), and pip 21.3 or newer. Python 3.15 is not usable yet: `spacy` declares `Requires-Python <3.15`.

```bash
# Clone and setup
git clone https://github.com/bryankldr/maxhrms.git
cd maxhrms

# Create virtual environment
python -m venv venv
source venv/bin/activate          # Linux/macOS
# .\venv\Scripts\Activate.ps1     # Windows PowerShell

# Upgrade pip FIRST (a venv inherits the system pip; older pip cannot
# read current wheel tags and falls back to compiling from source)
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Setup environment — .env ships in dual mode (production active, dev block commented)
cp .env.dist .env
# Edit .env: uncomment the DEV MODE block for local SQLite + runserver

# Initialize database (run via ./start.sh on Linux/macOS, or directly on Windows)
python manage.py migrate
python manage.py compilemessages
python manage.py collectstatic --noinput

# Run development server
python manage.py runserver 0.0.0.0:8000

# In a second terminal: run the background scheduler
python manage.py run_scheduler
```

> **Windows 10 users:** see [PANDUAN_INSTALL_WINDOWS.md](PANDUAN_INSTALL_WINDOWS.md) for a step-by-step guide (Docker or native install, Git Bash notes, troubleshooting).

On a new database the sign-in page shows an **Initialize Database** button. It asks for the `DB_INIT_PASSWORD` from your `.env`, then lets you create the first administrator.

> **Run the scheduler.** Scheduled jobs (automatic payslips, leave resets, work records, shift rotation, contract expiry, document and asset reminders, clearing expired sessions, trimming old job-run history) only run while `run_scheduler` is running. The Docker Compose file starts it for you as the `scheduler` service.

## 🛠 Installation

**Paling mudah — installer interaktif** (Linux/macOS/Git Bash):

```bash
./install.sh    # menu: [1] Docker stack  atau  [2] Native (venv + SQLite)
```

Mode Native menawarkan install **systemd service** di akhir (auto-start saat boot, auto-restart crash) via `sudo ./deploy/install-service.sh`.

- **Docker (dev):** `docker compose up --build` → http://localhost:8000
- **Docker (prod):** `cp .env.dist .env`, set secrets, `docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d`
- **Native/Linux:** `start.sh` wraps migrate + compilemessages + collectstatic, then runs the given command (`./start.sh python manage.py runserver 0.0.0.0:8000`); systemd units di `deploy/` untuk autostart
- **Windows 10 — portable bundle (non-teknis):** extract `MAX-HRMS-Portable.zip` → `setup.bat` → pilih SQLite/PostgreSQL + mode Service/Autostart/Manual. Detail: [PANDUAN_INSTALL_WINDOWS.md](PANDUAN_INSTALL_WINDOWS.md) Opsi C
- **Windows 10 — dari source:** [PANDUAN_INSTALL_WINDOWS.md](PANDUAN_INSTALL_WINDOWS.md) Opsi A/B, atau `install.bat`

## 💾 Backup & Restore

- **Docker:** `horilla_backup` app — Settings → Backup di UI (pg_dump + media zip, retensi `keep_count`), atau `docker compose exec db pg_dump`
- **Native SQLite:** copy file `*.sqlite3` (stop app dulu)
- **Native PostgreSQL / Bundle PG:** `pg_dump`/`pg_restore` tersedia; Bundle menyertakan full PostgreSQL binaries
- **Restore:** UI Settings → Backup → Restore, atau manual via `pg_restore`/file copy

Environment variables are documented in [.env.dist](.env.dist) — it is a dual-mode template (production active, development block included).

## 🔄 Upgrading

1. Read [CHANGELOG.md](CHANGELOG.md) for the versions you are skipping.
2. Back up the database and the media volume.
3. **Docker Compose from this repository** (it builds the image locally): `git pull`, then `docker compose up -d --build`.
4. **From source:** `git pull`, `pip install -r requirements.txt`, `python manage.py migrate`, `python manage.py compilemessages`, `python manage.py collectstatic`, then restart the web server and the scheduler.

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Setup

```bash
# Fork and clone your fork
git clone -b dev/v2.0 https://github.com/YOUR_USERNAME/maxhrms.git
cd maxhrms

# Create feature branch
git checkout -b feature/your-feature-name

# Install dependencies
pip install -r requirements.txt

# Enable the formatting and lint hooks (Black, isort, ruff)
pip install pre-commit
pre-commit install

# Run the tests for the app you changed
python manage.py test employee
```

### Code Standards

- Follow [PEP 8](https://pep8.org/) for Python code
- Format with [Black](https://black.readthedocs.io/) and sort imports with isort (`--profile black`); the pre-commit hooks above also run [ruff](https://docs.astral.sh/ruff/)
- Write tests for new features, and run the tests of the apps you changed (`make test-smoke` runs the full CI smoke set)
- New user-visible strings go through Django's translation functions (`__`, `{% trans %}`) — English and Indonesian catalogs must both be updated
- Update documentation for user-facing changes

## 🔒 Security

### Security Features

- 🔐 **Authentication & Authorization** - Permission-based access control
- 🔑 **Two-Factor Login** - Optional one-time code sent by email
- 🛡️ **Brute-Force Protection** - Account lockout after repeated failed logins, and rate limiting on the API
- 🔍 **Audit Trails** - Change history on records across the modules
- 🚫 **Input Validation** - XSS checks on saved text

### Reporting Security Issues

Please report security vulnerabilities via [GitHub Private Vulnerability Reporting](https://github.com/bryankldr/maxhrms/security/advisories/new), not email. Do not create public GitHub issues for security vulnerabilities. See [SECURITY.md](SECURITY.md) for full details.

### Security Best Practices

- Always use HTTPS in production
- Regularly update dependencies
- Use strong passwords and enable the optional two-factor login
- Never commit `.env` or secrets — the repo `.gitignore` already excludes them
- Monitor logs for suspicious activities

## 📞 Support

### Community Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/bryankldr/maxhrms/issues)
- ✨ **Feature Requests**: [GitHub Issues](https://github.com/bryankldr/maxhrms/issues)

## 📄 License

This project is licensed under the [LGPL-2.1 License](LICENSE) - see the LICENSE file for details. MAX HRMS is derived from Horilla HRMS (LGPL-2.1); upstream copyright notices are retained.

<div align="center">

**Made with ❤️ for MAX HRMS**

[⭐ Star us on GitHub](https://github.com/bryankldr/maxhrms) | [🐛 Report Bug](https://github.com/bryankldr/maxhrms/issues) | [💡 Request Feature](https://github.com/bryankldr/maxhrms/issues)

</div>
