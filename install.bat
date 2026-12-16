@echo off
setlocal EnableDelayedExpansion
REM ============================================================================
REM MAX HRMS Installer - Windows 10/11
REM Double-click or run: install.bat
REM ============================================================================
cd /d "%~dp0"

echo ==============================================
echo    MAX HRMS - Installer
echo ==============================================
echo   [1] Docker   - recommended, all services + docs
echo   [2] Native   - Python venv + SQLite, no Docker
echo   [3] Exit
echo ----------------------------------------------
set /p choice=Choose [1-3]: 

if "%choice%"=="3" exit /b 0

if "%choice%"=="1" goto docker
if "%choice%"=="2" goto native
echo Invalid choice.& pause & exit /b 1

REM ---------------------------------------------------------------------------
:docker
echo.
echo [*] Docker mode selected.
docker compose version >nul 2>&1
if errorlevel 1 (
    echo [X] Docker / docker compose not found. Install Docker Desktop first, or choose Native.
    pause & exit /b 1
)
docker compose up --build -d
if errorlevel 1 ( echo [X] docker compose failed. & pause & exit /b 1 )
echo.
echo [OK] Stack running:
echo     App  -^> http://localhost:8000
echo     Docs -^> http://localhost:8080
echo.
echo First boot takes ~5-10 min ^(migrations + collectstatic^).
echo Open http://localhost:8000 -^> Initialize Database -^> use DB_INIT_PASSWORD.
echo.
echo Useful commands:
echo     docker compose logs -f web
echo     docker compose ps
echo     docker compose down
pause & exit /b 0

REM ---------------------------------------------------------------------------
:native
echo.
echo [*] Native mode selected ^(Python venv + SQLite^).

set "PYEXE="
where py >nul 2>&1 && set "PYEXE=py -3"
if not defined PYEXE (
    where python >nul 2>&1 && set "PYEXE=python"
)
if not defined PYEXE (
    echo [X] Python not found. Install Python 3.12/3.13 from python.org ^(check "Add to PATH"^).
    pause & exit /b 1
)
%PYEXE% --version

if not exist venv\Scripts\activate.bat (
    echo [*] Creating virtualenv...
    %PYEXE% -m venv venv
    if errorlevel 1 ( echo [X] venv creation failed. & pause & exit /b 1 )
)
call venv\Scripts\activate.bat

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 ( echo [X] pip install failed. & pause & exit /b 1 )

set "NEED_ENV="
if not exist .env set "NEED_ENV=1"
findstr /C:"DB_HOST=db" .env >nul 2>&1 && set "NEED_ENV=1"
findstr /C:"DB_ENGINE=django.db.backends.postgresql" .env >nul 2>&1 && set "NEED_ENV=1"
findstr /C:"HORILLA_ENV=production" .env >nul 2>&1 && set "NEED_ENV=1"
if defined NEED_ENV (
    if exist .env copy .env .env.backup >nul
    echo [*] Creating .env ^(dev mode: SQLite, no Redis^)...
    > .env (
        echo DJANGO_SETTINGS_MODULE=horilla.settings
        echo SECRET_KEY=dev-secret-key-change-in-production
        echo DEBUG=True
        echo ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0,10.0.2.2
        echo CSRF_TRUSTED_ORIGINS=http://localhost:8000,http://10.0.2.2:8000
        echo TIME_ZONE=Asia/Jakarta
        echo DB_INIT_PASSWORD=dev-init-password-change-in-production
        echo DB_ENGINE=django.db.backends.sqlite3
        echo DB_NAME=horilla_dev.sqlite3
    )
) else (
    echo [!] .env already exists - not overwritten. Make sure dev mode is active.
)

echo [*] Enabling LAN access ^(firewall + ALLOWED_HOSTS^)...
if exist enable-lan.bat (
    call enable-lan.bat
) else (
    echo [--] enable-lan.bat tidak ditemukan - akses LAN manual via .env ALLOWED_HOSTS.
)

echo [*] Running migrations + collectstatic...
python manage.py migrate --noinput
python manage.py compilemessages
python manage.py collectstatic --noinput

echo.
echo [*] Checking Node.js for docs...
where npm >nul 2>&1
if not errorlevel 1 (
    echo [*] Building docs ^(VitePress^)...
    call npm ci --no-audit --no-fund
    set "DOCS_BASE=/docs/"
    call npm run docs:build
    set "DOCS_BASE="
) else (
    echo [!] Node.js not found - docs skipped. Install Node.js 20+ for docs.
)

echo [*] Starting scheduler + docs in background...
start /b "" cmd /c "python manage.py run_scheduler > scheduler.log 2>&1"
if exist docs\.vitepress\dist (
    where npm >nul 2>&1
    if not errorlevel 1 (
        start /b "" cmd /c "npx vitepress preview docs --port 8080 > docs-server.log 2>&1"
        echo      Docs -^> http://localhost:8080/docs/ ^(canonical: http://localhost:8000/docs/^)
        echo      ^(log: docs-server.log^)
    )
)

echo.
echo [OK] Starting app on http://localhost:8000
echo      Open app -^> Initialize Database -^> use DB_INIT_PASSWORD from .env
echo      Scheduler + docs running in background windows.
echo      For 24/7 production use Docker or systemd - see docs/deployment/.
echo.
echo Press Ctrl+C to stop.
python manage.py runserver 0.0.0.0:8000
pause
