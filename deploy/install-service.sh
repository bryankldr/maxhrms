#!/usr/bin/env bash
# ============================================================================
# MAX HRMS - install systemd services for a native (non-Docker) install.
#
# Creates + enables two units so the app starts on boot and restarts on
# crash, with no manual step:
#   maxhrms-web        -> gunicorn on :8000 (migrate + collectstatic first)
#   maxhrms-scheduler  -> background jobs (backups, reminders, reports)
#
# Usage:  sudo ./deploy/install-service.sh [/path/to/horilla-hr]
# ============================================================================
set -euo pipefail

APP_DIR="${1:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
APP_DIR="$(cd "$APP_DIR" && pwd)"
RUN_USER="${SUDO_USER:-$USER}"

[ "$(id -u)" = "0" ] || { echo "Run with sudo: sudo $0 $APP_DIR"; exit 1; }
[ -f "$APP_DIR/manage.py" ] || { echo "manage.py not found in $APP_DIR"; exit 1; }
[ -x "$APP_DIR/start.sh" ] || chmod +x "$APP_DIR/start.sh"

for unit in maxhrms-web maxhrms-scheduler; do
    sed -e "s|__APP_DIR__|$APP_DIR|g" -e "s|__RUN_USER__|$RUN_USER|g" \
        "$APP_DIR/deploy/$unit.service" > "/etc/systemd/system/$unit.service"
done

systemctl daemon-reload
systemctl enable --now maxhrms-web.service maxhrms-scheduler.service

echo
echo "Installed + started:"
echo "  systemctl status maxhrms-web        # web (gunicorn :8000)"
echo "  systemctl status maxhrms-scheduler  # background jobs"
echo "  journalctl -u maxhrms-web -f        # live logs"
echo
echo "The app now auto-starts on boot and restarts on crash."
echo "Stop everything:  systemctl stop maxhrms-web maxhrms-scheduler"
