@echo off
title Buds Tap Remote v2
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo Python is not installed. Run START-Buds-Remote.bat first.
    pause
    exit /b
)

echo Installing what's needed (only slow the first time)...
python -m pip install --quiet --user --disable-pip-version-check pynput winrt-runtime winrt-Windows.Foundation winrt-Windows.Foundation.Collections winrt-Windows.Media winrt-Windows.Media.Core winrt-Windows.Media.Playback 2>nul
echo.
echo IMPORTANT: pause any music or YouTube first, then tap your Buds.
echo.
python tap_remote_v2.py
pause
