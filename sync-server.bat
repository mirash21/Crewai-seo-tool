@echo off
REM Синхронизация проекта с сервером и сборка на сервере

REM Настройки
set SERVER_HOST=185.117.155.237
set SERVER_USER=root
set SERVER_PATH=/var/www/crewai-seo-tool

REM 1. Копируем исходные файлы (без .env, venv, .git)
echo Syncing files to server...
rsync -avz --exclude='.env' --exclude='venv' --exclude='.git' --exclude='logs' --exclude='__pycache__' \
  -e "ssh" . %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/

REM 2. На сервере собираем и запускаем
echo Building and starting containers on server...
ssh %SERVER_USER%@%SERVER_HOST% << 'EOF'
  cd %SERVER_PATH%

  # Копируем файл переменных окружения, если существует
  if [ -f .env ]; then
    echo "Using existing .env file"
  else
    echo "Warning: .env not found. Please create it first."
    exit 1
  fi

  # Пересобираем и запускаем
  docker-compose down
  docker-compose build --no-cache
  docker-compose up -d

  # Проверяем статус
  echo "Container status:"
  docker ps | grep crewai

  echo "Logs:"
  docker logs --tail 20 crewai-seo-tool
EOF

echo ========================================
echo Deployment completed!
echo Web interface: http://%SERVER_HOST%:8080
echo API: http://%SERVER_HOST%:8000
echo ========================================
