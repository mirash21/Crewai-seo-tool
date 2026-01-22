# 🔍 SEO Tool - Универсальный инструмент оптимизации контента

<div align="center">
  
![Python](https://img.shields.io/badge/python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green)
![Docker](https://img.shields.io/badge/docker-supported-blue)
![License](https://img.shields.io/badge/license-MIT-green)

[![Docker Stars](https://img.shields.io/docker/stars/crewai/seo-tool?logo=Docker)](https://hub.docker.com/r/crewai/seo-tool)

</div>

**SEO Tool** — это мощное веб-приложение для SEO-оптимизации контента на базе **CrewAI** и **OpenAI API**. Приложение анализирует контент, генерирует мета-теги, создаёт семантическое ядро и предоставляет рекомендации по улучшению SEO.

## ✨ Возможности

| Функционал | Описание |
|------------|-----------|
| 📊 **Анализ контента** | Подсчёт слов, предложений, оценка читаемости, анализ заголовков |
| 🏷️ **Мета-теги** | Генерация оптимизированных title, description, keywords |
| 🔑 **Семантическое ядро** | Основные, второстепенные и long-tail ключевые слова |
| 💡 **Рекомендации** | Приоритетные проблемы с решениями, быстрый результат |
| 🌐 **Загрузка URL** | Парсинг внешних страниц через прокси-сервер |
| 💾 **Кэширование** | Повторное использование результатов для идентичных запросов |
| 🌍 **Мультиязычность** | Поддержка русского и английского языков |
| 🐳 **Docker Ready** | Полная контейнеризация с docker-compose |
| 🔗 **MCP GitHub** | Интеграция с Model Context Protocol для работы с GitHub |

## 🚀 Быстрый старт

### Требования
- Docker & Docker Compose
- OpenAI API ключ (через прокси `api.proxyapi.ru`)

### Установка и запуск

```bash
# 1. Клонирование репозитория
git clone https://github.com/yourusername/crewai-seo-tool.git
cd crewai-seo-tool

# 2. Настройка переменных окружения
cp .env.example .env
# Отредактируйте .env и укажите ваш OPENAI_API_KEY

# 3. Запуск через Docker
docker-compose up -d

# 4. Доступ к приложению
# Веб-интерфейс: http://localhost/
# API документация: http://localhost/docs
# Health check: http://localhost/api/v1/health
```

### Локальный запуск

```bash
# Создание виртуального окружения
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# или
.venv\Scripts\activate  # Windows

# Установка зависимостей
pip install -r requirements.txt

# Настройка .env файла
echo "OPENAI_API_BASE=https://api.proxyapi.ru/openai/v1" >> .env
echo "OPENAI_API_KEY=your_key_here" >> .env

# Запуск API сервера
python -m uvicorn src.api.fastapi_app:app --host 0.0.0.0 --port 8000 --reload

# Запуск веб-сервера (в другом терминале)
python -m http.server 8080 --directory nginx

# Открытие приложения
# http://localhost:8080/index.html
```

## 🏗️ Архитектура

```
┌─────────────────────────────────────────┐
│         Docker Network                 │
│       (seo-network)                   │
├─────────────────────────────────────────┤
│                                       │
│  ┌─────────────────────────────┐      │
│  │      Nginx Container       │      │
│  │      Port: 80, 443        │      │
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

## 📁 Структура проекта

```
crewai-seo-tool/
├── src/                          # Исходный код
│   ├── api/                      # FastAPI API сервер
│   │   ├── fastapi_app.py       # Основной API файл
│   │   └── seo_service.py       # Главный сервис SEO
│   ├── config/                   # Конфигурация
│   │   └── config_loader.py     # Загрузка конфигурации
│   ├── seo/                      # SEO модули
│   │   ├── crew.py              # CrewAI агенты
│   │   ├── content_analyzer.py   # Анализ контента
│   │   ├── keyword_generator.py  # Генератор ключевых слов
│   │   └── meta_optimizer.py    # Оптимизация мета-тегов
│   ├── services/                 # Внешние сервисы
│   │   └── openai_client.py    # Клиент OpenAI API
│   └── utils/                    # Утилиты
│       ├── cache_manager.py      # Управление кэшем
│       └── logger.py            # Логирование
├── nginx/                       # Веб-интерфейс
│   ├── index.html               # Главная страница
│   └── nginx-docker.conf      # Nginx конфиг для Docker
├── docker-compose.yml            # Оркестрация сервисов
├── Dockerfile                  # Образ FastAPI
├── requirements.txt             # Зависимости Python
├── config.yaml                 # Основной конфиг
└── .env                        # Переменные окружения
```

## 🔌 API Эндпоинты

| Метод | Эндпоинт | Описание |
|--------|-----------|-----------|
| `POST` | `/api/v1/optimize/full` | Полная оптимизация контента |
| `POST` | `/api/v1/analyze/content` | Анализ контента |
| `POST` | `/api/v1/meta/generate` | Генерация мета-тегов |
| `POST` | `/api/v1/keywords/generate` | Генерация ключевых слов |
| `POST` | `/api/v1/recommendations` | Рекомендации по улучшению |
| `POST` | `/api/v1/fetch-url` | Загрузка контента по URL |
| `GET` | `/api/v1/health` | Проверка работоспособности |
| `GET` | `/api/v1/cache/stats` | Статистика кэша |
| `DELETE` | `/api/v1/cache` | Очистка кэша |

**Интерактивная документация API**: http://localhost/docs

## ⚙️ Конфигурация

### config.yaml
```yaml
openai:
  api_key: "${OPENAI_API_KEY}"
  model: "gpt-4o"
  temperature: 0.7
  max_tokens: 2000

crewai:
  verbose: true
  process: "sequential"

seo:
  min_keyword_density: 0.02
  max_keyword_density: 0.05
  optimal_title_length: 60
  optimal_description_length: 160

cache:
  enabled: true
  ttl: 3600

languages:
  - "ru"
  - "en"
```

### .env
```env
OPENAI_API_BASE=https://api.proxyapi.ru/openai/v1
OPENAI_API_KEY=your_api_key_here
```

## 🛠️ CrewAI Агенты

Приложение использует 4 специализированных AI-агента:

| Агент | Роль | Задача |
|--------|------|--------|
| **Content Analyst** | Анализ структуры и читаемости контента | Оценка читаемости, анализ заголовков, подсчёт слов |
| **Keyword Specialist** | Генерация семантического ядра | Создание основных, второстепенных и long-tail ключевых слов |
| **Meta Tag Expert** | Оптимизация мета-тегов | Генерация оптимизированных title и description |
| **SEO Strategist** | Стратегические рекомендации | Приоритетные проблемы, быстрый результат |

## 📦 Зависимости

- `crewai>=0.70.0` - AI агенты
- `openai>=1.14.0` - OpenAI API клиент
- `fastapi>=0.109.0` - Web framework
- `uvicorn>=0.27.0` - ASGI сервер
- `httpx>=0.26.0` - HTTP клиент
- `beautifulsoup4>=4.12.0` - Парсинг HTML
- `pydantic>=2.6.0` - Валидация данных
- `cachetools>=5.3.0` - Кэширование

## 🐳 Docker Команды

```bash
# Запуск контейнеров
docker-compose up -d

# Остановка
docker-compose down

# Перезапуск
docker-compose restart

# Просмотр логов
docker-compose logs -f

# Пересборка
docker-compose build --no-cache
```

## 🔒 Безопасность

- ✅ CORS middleware для безопасного взаимодействия
- ✅ Валидация входных данных (Pydantic)
- ✅ Обработка ошибок с информативными сообщениями
- ✅ Health checks для мониторинга
- ⚠️ **Не коммитить `.env` файл в Git!**

## 📝 Примеры использования

### Оптимизация контента через API

```bash
curl -X POST http://localhost/api/v1/optimize/full \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Ваш контент для оптимизации...",
    "title": "Заголовок страницы",
    "description": "Описание страницы",
    "language": "ru"
  }'
```

### Загрузка контента по URL

```bash
curl -X POST http://localhost/api/v1/fetch-url \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/page"
  }'
```

## 🧪 Тестирование

```bash
# Запуск тестов (если есть)
pytest tests/

# Health check
curl http://localhost/api/v1/health

# Тестирование API документации
# Откройте http://localhost/docs
```

## 🤝 Вклад

Мы приветствуем вклад! Вот как вы можете помочь:

1. **Fork** репозиторий
2. Создайте **feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit** ваши изменения (`git commit -m 'Add some AmazingFeature'`)
4. **Push** в ветку (`git push origin feature/AmazingFeature`)
5. Откройте **Pull Request**

## 📄 Лицензия

Этот проект распространяется под лицензией **MIT License**. Смотрите [LICENSE](LICENSE) для подробной информации.

## 👥 Авторы

- **Ваше Имя** - *Initial work*

## 🙏 Благодарности

- [CrewAI](https://www.crewai.com/) - AI агент фреймворк
- [OpenAI](https://openai.com/) - GPT модели
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [Nginx](https://nginx.org/) - Веб-сервер

## 📞 Поддержка

Если у вас возникли вопросы или проблемы:
1. Проверьте [Issues](https://github.com/mirash21/crewai-seo-tool/issues)
2. Создайте новый Issue с подробным описанием
3. Или свяжитесь с нами по email

## 🔗 MCP Интеграция с GitHub

Приложение поддерживает **Model Context Protocol (MCP)** для интеграции с GitHub:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_GITHUB_TOKEN"
      }
    }
  }
}
```

**Возможности через MCP**:
- 📝 Создание issues и PR через AI
- 📜 Анализ истории коммитов
- ⚙️ Мониторинг CI/CD workflow-ов
- 🔀 Автоматическое создание PR для исправлений

Подробнее в [MCP_SETUP.md](MCP_SETUP.md).

## 🗺️ Roadmap

- [ ] Поддержка дополнительных языков
- [ ] Экспорт результатов в PDF/Excel
- [ ] Интеграция с Google Search Console
- [ ] Автоматическое тестирование SEO
- [ ] WebSocket для real-time обновлений
- [ ] UI для управления кэшем
- [ ] MCP интеграция с Google Analytics

---

<div align="center">
  <sub>Built with ❤️ by SEO Tool Team</sub>
</div>
