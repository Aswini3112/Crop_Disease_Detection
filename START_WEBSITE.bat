@echo off
echo ============================================================
echo    Crop Disease Detection Website
echo ============================================================
echo.
echo Starting server...
echo.
echo URL: http://127.0.0.1:5000
echo Login: user / pass
echo.
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

cd /d "%~dp0"
python run_server.py

pause
