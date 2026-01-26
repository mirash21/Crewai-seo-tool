@echo off
REM Деплой через SSH и Docker Context

REM Настройки
set SERVER_HOST=your-server.com
set SERVER_USER=root
set IMAGE_NAME=crewai-seo-tool
set TAG=latest

REM Вариант 1: Через SSH прямая сборка на сервере
echo Deploying to server via SSH...

REM Копируем файлы на сервер
echo Copying files...
scp -r . %SERVER_USER%@%SERVER_HOST%:/tmp/crewai-seo-tool/

REM Собираем и запускаем на сервере
echo Building and running on server...
ssh %SERVER_USER%@%SERVER_HOST% << 'EOF'
  cd /tmp/crewai-seo-tool
  docker-compose down
  docker-compose build
  docker-compose up -d
  docker logs -f crewai-seo-tool
EOF

echo ========================================
echo Deploy completed!
echo Access at: http://%SERVER_HOST%:8000
echo ========================================

REM Вариант 2: Через Docker Buildx (должен быть настроен)
REM docker buildx build --push --platform linux/amd64 -f Dockerfile . -t %IMAGE_NAME%:%TAG%
