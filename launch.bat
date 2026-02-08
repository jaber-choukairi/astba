@echo off
REM ASTBA Backend Launcher for Windows
REM ====================================

setlocal enabledelayedexpansion

cd /d "%~dp0"

echo.
echo ====================================================================
echo ASTBA Backend - Windows Launcher
echo ====================================================================
echo.

python launch.py

pause
