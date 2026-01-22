@echo off
echo Stopping Docker containers...
cd /d "%~dp0"

docker-compose down

echo.
echo Containers stopped successfully!
echo.
echo To remove volumes: docker-compose down -v
echo To remove images: docker-compose down --rmi all
