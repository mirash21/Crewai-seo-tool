#!/bin/bash
# Скрипт для обновления на сервере с Docker Hub

# Настройки
IMAGE_NAME="mirash21/crewai-seo-tool"
IMAGE_TAG="latest"
COMPOSE_FILE="docker-compose-hub.yml"

echo "Updating Docker image from Docker Hub..."

# 1. Получаем последний образ
echo "Pulling latest image..."
docker pull ${IMAGE_NAME}:${IMAGE_TAG}

# 2. Останавливаем старые контейнеры
echo "Stopping old containers..."
docker-compose -f ${COMPOSE_FILE} down

# 3. Запускаем новые контейнеры
echo "Starting new containers..."
docker-compose -f ${COMPOSE_FILE} up -d

# 4. Очищаем старые образы (опционально)
echo "Cleaning up old images..."
docker image prune -f

# 5. Проверяем статус
echo "Checking container status..."
docker ps | grep crewai

echo "========================================"
echo "Update completed!"
echo "Web interface: http://mirashvds.ru:8080"
echo "API: http://mirashvds.ru:8000"
echo "========================================"
