#!/bin/bash
# Non-Docker equivalent of docker/entrypoint.sh release tasks.
# Runs pending migrations, compiles translations and collects static files,
# then execs the given command (e.g. runserver or gunicorn).
#
# Usage:
#   ./start.sh manage.py runserver 0.0.0.0:8000
#   ./start.sh gunicorn maxhrms.wsgi:application --bind 0.0.0.0:8000
# (a leading "python"/"python3" arg is accepted and ignored)
#
# MAXHRMS_SKIP_RELEASE_TASKS=1 skips migrate/compilemessages/collectstatic
# (same flag as the Docker entrypoint).
set -e
cd "$(dirname "$0")"

PYTHON="python3"
[ -x "venv/bin/python" ] && PYTHON="venv/bin/python"
[ -x ".venv/bin/python" ] && PYTHON=".venv/bin/python"

# tolerate "./start.sh python manage.py ..." -- the interpreter is chosen above
case "${1:-}" in
  python|python3|python*) shift ;;
esac

# no args -> langsung jalankan dev server di 0.0.0.0:8000
if [ $# -eq 0 ]; then
  set -- manage.py runserver 0.0.0.0:8000
fi

if [ "${MAXHRMS_SKIP_RELEASE_TASKS:-0}" = "1" ]; then
  echo "MAXHRMS_SKIP_RELEASE_TASKS=1 -- skipping migrate/compilemessages/collectstatic."
  exec "$PYTHON" "$@"
fi

echo "Running database migrations..."
"$PYTHON" manage.py migrate --noinput

echo "Compiling translation catalogs..."
"$PYTHON" manage.py compilemessages --noinput 2>/dev/null || true

echo "Collecting static files..."
"$PYTHON" manage.py collectstatic --noinput --clear

echo "Starting: $*"
exec "$PYTHON" "$@"
