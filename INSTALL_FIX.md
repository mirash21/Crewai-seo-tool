# Решение проблемы сборки regex и tiktoken на Windows

## Проблема
При установке пакетов `regex` и `tiktoken` возникает ошибка:
```
ERROR: Failed building wheel for tiktoken
error: can't find Rust compiler
```

Это происходит потому, что pip пытается собрать пакеты из исходников вместо использования готовых wheel.

## Решение

### Вариант 1: Автоматическое исправление (рекомендуется)
Запустите скрипт:
```powershell
.\fix_build_errors.ps1
```

### Вариант 2: Ручная установка

1. **Очистите кэш pip:**
```powershell
.\venv\Scripts\pip.exe cache purge
```

2. **Обновите инструменты сборки:**
```powershell
.\venv\Scripts\pip.exe install --upgrade pip setuptools wheel --no-cache-dir
```

3. **Установите пакеты только из готовых wheel:**
```powershell
.\venv\Scripts\pip.exe install --only-binary :all: --no-cache-dir regex tiktoken
```

### Вариант 3: Если устанавливаете из requirements.txt

Добавьте флаг `--only-binary`:
```powershell
.\venv\Scripts\pip.exe install --only-binary :all: --no-cache-dir -r requirements.txt
```

Или укажите конкретные пакеты:
```powershell
.\venv\Scripts\pip.exe install --only-binary regex,tiktoken --no-cache-dir -r requirements.txt
```

## Проверка установки

Проверьте, что пакеты работают:
```powershell
.\venv\Scripts\python.exe -c "import regex; import tiktoken; print('OK')"
```

## Примечания

- Флаг `--only-binary :all:` заставляет pip использовать только готовые wheel пакеты
- Флаг `--no-cache-dir` предотвращает использование повреждённого кэша
- Если проблема сохраняется, попробуйте переустановить пакеты:
  ```powershell
  .\venv\Scripts\pip.exe uninstall -y regex tiktoken
  .\venv\Scripts\pip.exe install --only-binary :all: --no-cache-dir regex tiktoken
  ```
