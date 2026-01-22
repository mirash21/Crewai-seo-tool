@echo off
echo Starting Docker containers...
cd /d "%~dp0"

docker-compose up -d

echo.
echo Containers started successfully!
echo.
echo Access the application at:
echo   - Web Interface: http://localhost/
echo   - API Health: http://localhost/api/v1/health
echo   - API Docs: http://localhost/docs
echo.
echo To view logs, run: docker-compose logs -f
echo To stop containers, run: docker-compose down
