# Docker Deployment Guide

## Структура Docker контейнеров

```
┌─────────────────────────────────────────┐
│         Docker Network                 │
│       (seo-network)                   │
├─────────────────────────────────────────┤
│                                       │
│  ┌─────────────────────────────┐      │
│  │      Nginx Container       │      │
│  │      Port: 80             │      │
│  │      - Static files        │      │
│  │      - Reverse proxy       │      │
│  └──────────────┬────────────┘      │
│                 │                    │
│                 ↓ API requests      │
│  ┌─────────────────────────────┐      │
│  │   FastAPI Container        │      │
│  │   Port: 8000              │      │
│  │   - SEO Service            │      │
│  │   - CrewAI Agents          │      │
│  │   - OpenAI Client          │      │
│  └─────────────────────────────┘      │
│                                       │
└─────────────────────────────────────────┘
```

## Docker файлы проекта

| Файл | Описание |
|------|----------|
| `Dockerfile` | Образ FastAPI приложения |
| `docker-compose.yml` | Оркестрация всех сервисов |
| `nginx/nginx-docker.conf` | Конфигурация Nginx для Docker |
| `.dockerignore` | Исключения при сборке |
| `docker-build.bat` | Сборка образов |
| `docker-start.bat` | Запуск контейнеров |
| `docker-stop.bat` | Остановка контейнеров |
| `docker-logs.bat` | Просмотр логов |
| `docker-rebuild.bat` | Пересборка контейнеров |

## Быстрый старт

### 1. Настройка `.env` файла
Создайте или отредактируйте `.env` в корне проекта:
```env
OPENAI_API_BASE=https://api.proxyapi.ru/openai/v1
OPENAI_API_KEY=your_api_key_here
```

### 2. Сборка образов
```batch
docker-build.bat
```
или
```bash
docker-compose build
```

### 3. Запуск контейнеров
```batch
docker-start.bat
```
или
```bash
docker-compose up -d
```

### 4. Доступ к приложению
- **Веб-интерфейс**: http://localhost/
- **API Health**: http://localhost/api/v1/health
- **API Documentation**: http://localhost/docs

## Docker команды

### Управление контейнерами
```bash
# Запуск
docker-compose up -d

# Остановка
docker-compose down

# Перезапуск
docker-compose restart

# Просмотр статуса
docker-compose ps

# Просмотр логов
docker-compose logs -f

# Просмотр логов конкретного сервиса
docker-compose logs -f api
docker-compose logs -f nginx
```

### Управление образами
```bash
# Сборка образов
docker-compose build

# Пересборка без кэша
docker-compose build --no-cache

# Удаление остановленных контейнеров
docker-compose rm

# Удаление всех ресурсов
docker-compose down --rmi all --volumes
```

## Docker Compose сервисы

### API сервис (FastAPI)
```yaml
api:
  build: .
  ports:
    - "8000:8000"
  volumes:
    - ./src:/app/src
    - ./config.yaml:/app/config.yaml
    - ./logs:/app/logs
  env_file:
    - .env
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:8000/api/v1/health"]
```

### Nginx сервис
```yaml
nginx:
  image: nginx:alpine
  ports:
    - "80:80"
  volumes:
    - ./nginx/index.html:/usr/share/nginx/html/index.html
    - ./nginx/nginx-docker.conf:/etc/nginx/conf.d/default.conf
  depends_on:
    - api
```

## Монтирование volum'ов

| Путь на хосте | Путь в контейнере | Описание |
|---------------|------------------|----------|
| `./src` | `/app/src` | Исходный код (hot-reload) |
| `./config.yaml` | `/app/config.yaml` | Конфигурация |
| `./logs` | `/app/logs` | Логи приложения |
| `./nginx/index.html` | `/usr/share/nginx/html/index.html` | HTML файл |
| `./nginx/nginx-docker.conf` | `/etc/nginx/conf.d/default.conf` | Nginx конфиг |

## Health Checks

Контейнер API имеет health check, который проверяет:
```bash
curl -f http://localhost:8000/api/v1/health
```

Статус контейнеров:
```bash
docker-compose ps
```

## Логи

### Просмотр всех логов
```batch
docker-logs.bat
```
или
```bash
docker-compose logs -f
```

### Логи конкретного сервиса
```bash
# API логи
docker-compose logs -f api

# Nginx логи
docker-compose logs -f nginx
```

### Логи в файлы
```bash
# Сохранить логи в файл
docker-compose logs > docker-logs.txt
```

## Траблшутинг

### Контейнер не запускается
```bash
# Проверьте логи
docker-compose logs api

# Проверьте конфигурацию
docker-compose config

# Пересоберите образ
docker-compose build --no-cache api
```

### Ошибка подключения к API
```bash
# Проверьте сеть
docker network ls
docker network inspect crewai_seo-network

# Проверьтеhealth check
docker exec seo-tool-api curl http://localhost:8000/api/v1/health
```

### Проблемы с Nginx
```bash
# Проверьте конфигурацию
docker exec seo-tool-nginx nginx -t

# Перезагрузите Nginx
docker exec seo-tool-nginx nginx -s reload
```

### Очистка и полный перезапуск
```batch
docker-rebuild.bat
```

## Производительность

### Оптимизация сборки
- Используйте `.dockerignore` для исключения ненужных файлов
- Кэшируйте слои (требования устанавливаются первыми)
- Используйте многоэтапную сборку (multi-stage builds)

### Оптимизация runtime
- Ограничьте ресурсы:
  ```yaml
  deploy:
    resources:
      limits:
        cpus: '1'
        memory: 1G
      reservations:
        cpus: '0.5'
        memory: 512M
  ```

## Безопасность

### Рекомендации
1. Не коммитьте `.env` файл в Git
2. Используйте Docker secrets для чувствительных данных
3. Ограничьте права доступа контейнеров
4. Регулярно обновляйте образы
5. Используйте HTTPS в продакшене

### Пример с secrets
```yaml
secrets:
  openai_api_key:
    file: ./secrets/openai_api_key.txt

services:
  api:
    secrets:
      - openai_api_key
```

## Деплой в продакшен

### Варианты деплоя
1. **VPS с Docker Compose**
2. **Kubernetes** (k8s)
3. **Docker Swarm**
4. **Cloud services** (AWS ECS, Google Cloud Run)

### Подготовка к продакшену
1. Замените пароли/ключи на secrets
2. Настройте HTTPS (SSL сертификаты)
3. Настройте логирование в централизованный сервис
4. Настройте мониторинг (Prometheus, Grafana)
5. Настройте автоматический рестарт при ошибках

## Полезные команды

```bash
# Войти в контейнер
docker exec -it seo-tool-api bash

# Выполнить команду в контейнере
docker exec seo-tool-api python -c "import os; print(os.getenv('OPENAI_API_BASE'))"

# Размер образов
docker images

# Размер контейнеров
docker ps -s

# Очистка неиспользуемых ресурсов
docker system prune -a
```

## Сравнение: Локальный vs Docker

| Характеристика | Локальный запуск | Docker |
|---------------|----------------|--------|
| Изоляция | ❌ | ✅ |
| Портабельность | ❌ | ✅ |
| Масштабируемость | ❌ | ✅ |
| Легкость разработки | ✅ | ⚠️ |
| Ресурсы | ⚠️ | ✅ |
| Восстановление | ❌ | ✅ |
