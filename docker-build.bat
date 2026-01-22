@echo off
echo Building Docker images...
cd /d "%~dp0"

echo Building API image...
docker-compose build api

echo Building Nginx image...
docker-compose build nginx

echo.
echo Build complete!
echo.
echo To start the application, run: docker-compose up -d
