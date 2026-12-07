@echo off
title Buds Tap Remote
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo.
    echo  Python is not installed yet.
    echo  Opening the Microsoft Store page for Python - click "Get",
    echo  wait for it to finish, then double-click this file again.
    echo.
    start ms-windows-store://pdp/?productid=9NCVDN91XZQP
    pause
    exit /b
)

echo Installing what's needed (only slow the first time)...
python -m pip install --quiet --user pynput
echo.
echo Ready! Tap your Galaxy Buds and watch this window.
echo Close this window to stop.
echo.
python tap_remote.py
pause
