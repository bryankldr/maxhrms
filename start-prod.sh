#!/bin/bash
# ============================================================================
# MAX HRMS - start-prod.sh
# Daily production launcher: native app (gunicorn) + run_scheduler, backed by
# the Postgres Docker container (maxhrms-db-1).
#
# Usage:
#   ./start-prod.sh            # port 8001, 3 workers
#   PORT=8080 ./start-prod.sh  # custom port
#   WEB_WORKERS=2 ./start-prod.sh
#
# Secrets (SECRET_KEY, DB_INIT_PASSWORD) are generated once into .env.prod
# (gitignored) and reused on every start. Ctrl+C stops web + scheduler.
# ============================================================================
set -euo pipefail
cd "$(dirname "$0")"

PORT="${PORT:-8001}"
WEB_WORKERS="${WEB_WORKERS:-3}"
DB_CONTAINER="${DB_CONTAINER:-maxhrms-db-1}"
ENV_FILE=".env.prod"
PYTHON="venv/bin/python"
[ -x ".venv/bin/python" ] && PYTHON=".venv/bin/python"

# --- 1. Postgres container ---------------------------------------------------
if ! docker ps --format '{{.Names}}' | grep -qx "$DB_CONTAINER"; then
    echo "Starting Postgres container ($DB_CONTAINER)..."
    docker start "$DB_CONTAINER" 2>/dev/null \
        || docker compose -f docker-compose.yml -f docker-compose.dbport.yml up -d db
fi

# --- 2. Secrets -------------------------------------------------------------
if [ ! -f "$ENV_FILE" ]; then
    echo "Generating production secrets into $ENV_FILE ..."
    SECRET_KEY_VAL="$("$PYTHON" -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())' 2>/dev/null)"
    DB_INIT_PW="$("$PYTHON" -c 'import secrets; print(secrets.token_hex(24))')"
    # single-quote values: SECRET_KEY may contain @ ^ etc. that break sourcing
    printf "SECRET_KEY='%s'\nDB_INIT_PASSWORD='%s'\n" "$SECRET_KEY_VAL" "$DB_INIT_PW" > "$ENV_FILE"
    chmod 600 "$ENV_FILE"
fi
set -a
# shellcheck disable=SC1090
. "./$ENV_FILE"
set +a

# --- 3. App environment -----------------------------------------------------
export DATABASE_URL="${DATABASE_URL:-postgres://maxhrms_user:maxhrms_pass@localhost:5432/maxhrms_db}"
export REDIS_URL="${REDIS_URL:-}"
export ALLOWED_HOSTS="${ALLOWED_HOSTS:-localhost,127.0.0.1,192.168.1.5}"
export CSRF_TRUSTED_ORIGINS="${CSRF_TRUSTED_ORIGINS:-http://localhost:${PORT},http://192.168.1.5:${PORT}}"
export DEBUG="${DEBUG:-False}"
export HORILLA_ENV="${HORILLA_ENV:-production}"

# --- 4. Release tasks -------------------------------------------------------
echo "Running database migrations..."
"$PYTHON" manage.py migrate --noinput

echo "Compiling translation catalogs..."
"$PYTHON" manage.py compilemessages --noinput 2>/dev/null || true

echo "Collecting static files..."
"$PYTHON" manage.py collectstatic --noinput --clear

# --- 5. Launch web + scheduler ----------------------------------------------
echo "Starting MAX HRMS production on port $PORT ($WEB_WORKERS workers)..."
"$PYTHON" -m gunicorn horilla.wsgi:application \
    --bind "0.0.0.0:${PORT}" \
    --workers "$WEB_WORKERS" \
    --timeout 120 \
    --access-logfile - &
WEB_PID=$!

"$PYTHON" manage.py run_scheduler &
SCHED_PID=$!

cleanup() {
    echo ""
    echo "Stopping MAX HRMS (web pid=$WEB_PID, scheduler pid=$SCHED_PID)..."
    kill "$WEB_PID" "$SCHED_PID" 2>/dev/null || true
    wait "$WEB_PID" "$SCHED_PID" 2>/dev/null || true
    exit 0
}
trap cleanup INT TERM

echo "Web:      http://localhost:${PORT}  (LAN: http://192.168.1.5:${PORT})"
echo "Press Ctrl+C to stop."
wait
