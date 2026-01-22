# Вклад в проект SEO Tool

Благодарим вас за интерес к внесению вклада в проект SEO Tool!

## Как внести вклад?

### Сообщение о проблемах

Если вы нашли ошибку или у вас есть предложение:
1. Проверьте [существующие issues](https://github.com/yourusername/crewai-seo-tool/issues)
2. Создайте новый issue с подробным описанием:
   - Название
   - Описание проблемы
   - Шаги воспроизведения
   - Ожидаемое поведение
   - Фактическое поведение
   - Скриншоты (если применимо)
   - Версия

### Pull Requests

1. **Fork** репозиторий
2. Создайте ветку для вашей функции:
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Внесите изменения**:
   - Следуйте существующему стилю кода
   - Добавьте тесты (если применимо)
   - Обновите документацию
4. **Commit** изменения:
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
5. **Push** в ветку:
   ```bash
   git push origin feature/AmazingFeature
   ```
6. **Откройте Pull Request**

## Стандарты кода

- **Python**: PEP 8
- **JavaScript**: ESLint
- **HTML/CSS**: Следуйте существующему стилю
- **Коммиты**: Используйте [Conventional Commits](https://www.conventionalcommits.org/)
  ```
  feat: add new feature
  fix: correct bug
  docs: update documentation
  style: format code
  refactor: refactor code
  test: add tests
  chore: update build
  ```

## Структура проекта

```
src/
├── api/          # API эндпоинты
├── config/       # Конфигурация
├── seo/          # SEO логика и агенты
├── services/     # Внешние сервисы (OpenAI)
└── utils/        # Утилиты
```

## Разработка

### Локальная настройка

```bash
# Клонирование репозитория
git clone https://github.com/yourusername/crewai-seo-tool.git
cd crewai-seo-tool

# Создание виртуального окружения
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# или
.venv\Scripts\activate  # Windows

# Установка зависимостей
pip install -r requirements.txt
pip install -r requirements-dev.txt  # для разработки

# Настройка .env
cp .env.example .env
# Отредактируйте .env

# Запуск
python -m uvicorn src.api.fastapi_app:app --reload
```

### Docker разработка

```bash
# Запуск контейнеров с hot-reload
docker-compose up -d

# Просмотр логов
docker-compose logs -f

# Вход в контейнер
docker exec -it seo-tool-api bash
```

### Тестирование

```bash
# Запуск всех тестов
pytest

# С покрытием
pytest --cov=src

# Конкретный тест
pytest tests/test_api.py::test_health_check
```

### Линтеры

```bash
# Python
flake8 src/
black src/
isort src/

# Стиль
pylint src/
```

## Рекомендации

- ✅ Пишите понятные коммиты
- ✅ Добавляйте тесты для новых функций
- ✅ Обновляйте документацию
- ✅ Следуйте существующему стилю
- ✅ Пишите тесты перед кодом (TDD)
- ❌ Не комитьте `.env` файлы
- ❌ Не комитьте IDE настройки
- ❌ Не добавляйте чувствительные данные

## Обзор кода

Каждый PR проходит обзор кода. Обратите внимание:
- Код соответствует стандартам
- Тесты проходят
- Документация обновлена
- Нет merge конфликтов

## Лицензия

Внося вклад, вы соглашаетесь на лицензию проекта (MIT).

## Вопросы?

Свяжитесь с нами:
- Email: support@example.com
- GitHub Issues: https://github.com/yourusername/crewai-seo-tool/issues

Спасибо за ваш вклад! 🙏
