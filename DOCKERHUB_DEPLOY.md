# Docker Hub Автоматический Деплой

## Схема работы

```
Git Push → GitHub Actions → Docker Hub → Server Pull → Update
```

## Настройка

### 1. GitHub Secrets

Перейдите на GitHub: `Settings → Secrets → Actions`

Добавьте следующие секреты:

| Имя | Значение |
|------|----------|
| `DOCKERHUB_USERNAME` | mirash21 |
| `DOCKERHUB_TOKEN` | Access Token с Docker Hub |

### 2. Создать Docker Hub Token

1. Перейдите на https://hub.docker.com/settings/security
2. Нажмите "New Access Token"
3. Description: `GitHub Actions`
4. Access permissions: ☑️ Read, ☑️ Write
5. Нажмите "Generate" и скопируйте токен

### 3. На сервере

```bash
# Создайте директорию
mkdir -p /var/www/crewai-seo-tool
cd /var/www/crewai-seo-tool

# Скопируйте .env файл
cp .env.example .env
# Отредактируйте .env с вашими ключами

# Скопируйте docker-compose-hub.yml
# (с локальной машины)
scp docker-compose-hub.yml root@185.117.155.237:/var/www/crewai-seo-tool/

# Первый запуск
docker-compose -f docker-compose-hub.yml up -d
```

## Автоматический Деплой

### Способ 1: Через скрипт (рекомендуется)

**На локальной машине:**
```powershell
.\deploy-hub.bat
```

Скрипт:
1. Коммитит и пушит в GitHub
2. GitHub Actions билдит и публикует на Docker Hub
3. Обновляет сервер с нового образа

### Способ 2: Вручную

**1. Пуш в GitHub:**
```bash
git add .
git commit -m "Update"
git push origin main
```

**2. Ждите 2-3 минуты** - GitHub Actions соберет образ

**3. На сервере:**
```bash
cd /var/www/crewai-seo-tool
./update-server.sh
```

Или одной командой:
```bash
ssh root@185.117.155.237 "cd /var/www/crewai-seo-tool && ./update-server.sh"
```

## Преимущества этого подхода

✅ Быстрое обновление (только pull образа)
✅ Автоматизация через GitHub Actions
✅ Контроль версий (docker tags)
✅ Легкий rollback (docker pull previous-tag)
✅ Кэширование слоев (быстрый pull)

## Проверка статуса

### GitHub Actions
https://github.com/mirash21/Crewai-seo-tool/actions

### Docker Hub
https://hub.docker.com/r/mirash2008/crewai-seo-tool

### На сервере
```bash
docker ps | grep crewai
docker logs crewai-seo-tool
```

## Troubleshooting

### Образ не обновляется
```bash
docker pull mirash2008/crewai-seo-tool:latest --no-cache
```

### Контейнер не запускается
```bash
docker-compose -f docker-compose-hub.yml logs
```

### Нужно откатиться на предыдущую версию
```bash
# На сервере
docker pull mirash2008/crewai-seo-tool:previous-tag
# Отредактируйте docker-compose-hub.yml с тегом
docker-compose -f docker-compose-hub.yml up -d
```
