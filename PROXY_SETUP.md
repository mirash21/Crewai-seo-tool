# Настройка прокси для OpenAI API

## Проблема
OpenAI API возвращает ошибку 403 "unsupported_country_region_territory" из-за ограничений по региону (РФ).

## Решения

### Вариант 1: Использование переменных окружения (Рекомендуется)

Создайте файл `.env` в корне проекта:

```bash
# Для Windows CMD
set HTTP_PROXY=http://your-proxy-server:port
set HTTPS_PROXY=http://your-proxy-server:port
set OPENAI_API_KEY=your_api_key_here

# Для Windows PowerShell
$env:HTTP_PROXY="http://your-proxy-server:port"
$env:HTTPS_PROXY="http://your-proxy-server:port"
$env:OPENAI_API_KEY="your_api_key_here"

# Для Linux/Mac
export HTTP_PROXY=http://your-proxy-server:port
export HTTPS_PROXY=http://your-proxy-server:port
export OPENAI_API_KEY=your_api_key_here
```

### Вариант 2: Настройка в config.yaml

Отредактируйте файл `config.yaml`:

```yaml
openai:
  api_key: "${OPENAI_API_KEY}"
  model: "gpt-4o"
  temperature: 0.7
  max_tokens: 2000
  proxy: "http://your-proxy-server:port"  # Раскомментируйте и укажите прокси
```

### Вариант 3: Использование VPN

1. Подключите VPN (рекомендуемые: NordVPN, Surfshark, ProtonVPN)
2. Убедитесь, что VPN работает
3. Запустите приложение

### Бесплатные прокси (не рекомендуется для продакшена)

```
# Сайты с бесплатными прокси:
# - https://free-proxy-list.net/
# - https://hideip.me/ru/proxy-list
# - https://spys.one/proxys/ru/

# Формат: http://ip:port
# Пример: http://185.217.100.10:3128
```

## Проверка подключения

После настройки прокси, проверьте подключение:

```bash
curl -x http://your-proxy:port https://api.openai.com/v1/models
```

## Запуск с прокси

1. Настройте прокси одним из способов выше
2. Перезапустите API сервер: `update_and_restart.bat`
3. Откройте `http://localhost:8080/index.html` в браузере

## Альтернативы OpenAI API

Если прокси недоступен, можно использовать альтернативные сервисы:

- **OpenRouter**: https://openrouter.ai/ - поддерживает множество моделей
- **Together AI**: https://www.together.ai/
- **Groq**: https://groq.com/
- **Anthropic Claude**: https://www.anthropic.com/

Для использования альтернативного API измените `base_url` в `src/services/openai_client.py`.
