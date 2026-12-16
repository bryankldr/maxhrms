@echo off
chcp 65001 >nul
setlocal
title MAX HRMS - Enable LAN Access
cd /d "%~dp0"
echo ============================================================
echo   MAX HRMS - Enable LAN Access
echo ============================================================
echo.
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo  [!] Butuh Administrator untuk firewall rule.
    echo      UAC akan muncul - setujui sekali.
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0enable-lan.ps1" %1
echo.
pause
