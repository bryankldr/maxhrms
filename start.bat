@echo off
setlocal
REM ============================================================================
REM MAX HRMS start.bat - Windows equivalent of start.sh
REM Runs pending migrations, compiles translations, collects static files,
REM then runs the given command (e.g. manage.py runserver 0.0.0.0:8000).
REM
REM Usage:
REM   start.bat manage.py runserver 0.0.0.0:8000
REM   start.bat manage.py run_scheduler
REM HORILLA_SKIP_RELEASE_TASKS=1 skips migrate/compilemessages/collectstatic.
REM ============================================================================
cd /d "%~dp0"

set "PYTHON=python"
if exist "venv\Scripts\python.exe" set "PYTHON=venv\Scripts\python.exe"
if exist ".venv\Scripts\python.exe" set "PYTHON=.venv\Scripts\python.exe"

REM tolerate leading python/python3/python.exe arg
set "SKIP_ARG="
:checkarg
if "%~1"=="" goto argsdone
if /i "%~1"=="python" goto shiftarg
if /i "%~1"=="python3" goto shiftarg
if /i "%~1"=="python.exe" goto shiftarg
if /i "%~1"=="py" goto shiftarg
goto argsdone
:shiftarg
shift
goto checkarg
:argsdone

if "%HORILLA_SKIP_RELEASE_TASKS%"=="1" (
    echo HORILLA_SKIP_RELEASE_TASKS=1 -- skipping migrate/compilemessages/collectstatic.
    "%PYTHON%" %*
    exit /b %errorlevel%
)

echo Running database migrations...
"%PYTHON%" manage.py migrate --noinput
if errorlevel 1 exit /b 1

echo Compiling translation catalogs...
"%PYTHON%" manage.py compilemessages --noinput 2>nul

echo Collecting static files...
"%PYTHON%" manage.py collectstatic --noinput --clear
if errorlevel 1 exit /b 1

echo Starting: %*
"%PYTHON%" %*
exit /b %errorlevel%
