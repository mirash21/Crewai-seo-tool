@echo off
cd /d "%~dp0"
echo Viewing Docker logs...
echo Press Ctrl+C to stop
echo.
docker-compose logs -f
