@echo off
REM Синхронизация проекта с сервером через SCP

REM Настройки
set SERVER_HOST=185.117.155.237
set SERVER_USER=root
set SERVER_PATH=/var/www/crewai-seo-tool

echo Creating directory on server...
ssh %SERVER_USER%@%SERVER_HOST% "mkdir -p %SERVER_PATH%"

echo Syncing files to server...
echo Copying configuration files...
scp docker-compose.yml %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/
scp Dockerfile %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/
scp config.yaml %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/
scp requirements.txt %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/

echo Copying source code...
scp -r src %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/

echo Building and starting containers on server...
ssh %SERVER_USER%@%SERVER_HOST% "cd %SERVER_PATH% && docker-compose down && docker-compose build --no-cache && docker-compose up -d && docker ps | grep crewai"

echo ========================================
echo Deployment completed!
echo Web interface: http://%SERVER_HOST%:8080
echo API: http://%SERVER_HOST%:8000
echo ========================================
