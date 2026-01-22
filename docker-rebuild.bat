@echo off
echo Rebuilding Docker containers...
cd /d "%~dp0"

echo Stopping containers...
docker-compose down

echo Removing old images...
docker-compose build --no-cache

echo Starting containers...
docker-compose up -d

echo.
echo Rebuild complete!
echo.
echo Access the application at http://localhost/
