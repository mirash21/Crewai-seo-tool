@echo off
REM Деплой через Docker Hub

set SERVER_HOST=185.117.155.237
set SERVER_USER=root
set SERVER_PATH=/var/www/crewai-seo-tool

echo ========================================
echo Deployment via Docker Hub
echo ========================================

REM 1. Публикуем на GitHub (запускает GitHub Action -> Docker Hub)
echo Step 1: Pushing to GitHub...
git add .
git commit -m "Deploy via Docker Hub"
git push origin main

echo.
echo Step 2: GitHub Actions building and pushing to Docker Hub...
echo Wait 2-3 minutes for the build to complete.
timeout /t 120

echo.
echo Step 3: Updating server...
echo Copying docker-compose-hub.yml to server...
scp docker-compose-hub.yml %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/

echo Copying update script to server...
scp update-server.sh %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/

echo Running update on server...
ssh %SERVER_USER%@%SERVER_HOST% "cd %SERVER_PATH% && chmod +x update-server.sh && ./update-server.sh"

echo ========================================
echo Deployment completed!
echo Check: http://%SERVER_HOST%:8000
echo ========================================
