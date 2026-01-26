# Проблема совместимости CrewAI с Python 3.14

## Проблема

CrewAI имеет ограничения зависимостей, которые несовместимы с Python 3.14:

1. **Новые версии CrewAI (0.10.0+) требуют:** `regex<2024.0.0,>=2023.12.25`
2. **Для Python 3.14 доступны только:** `regex>=2025.7.29` (новые версии)
3. **Старые версии CrewAI (0.1.24) несовместимы** с Python 3.14 из-за проблем с Pydantic v1

## Решения

### Вариант 1: Использовать Python 3.11 или 3.12 (рекомендуется)

1. **Создайте новое виртуальное окружение с Python 3.11 или 3.12:**
```powershell
# Если у вас установлен Python 3.11 или 3.12
python3.11 -m venv venv311
# или
python3.12 -m venv venv312

# Активируйте окружение
.\venv311\Scripts\Activate.ps1
# или
.\venv312\Scripts\Activate.ps1

# Установите CrewAI
pip install --upgrade pip setuptools wheel
pip install crewai
```

2. **Или используйте pyenv для управления версиями Python:**
```powershell
# Установите pyenv-win (если еще не установлен)
# https://github.com/pyenv-win/pyenv-win

pyenv install 3.12.0
pyenv local 3.12.0
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install crewai
```

### Вариант 2: Использовать текущую установку с ограничениями

Текущая установка (`crewai==0.1.24`) работает, но имеет ограничения:
- Старая версия с ограниченным функционалом
- Проблемы совместимости с некоторыми зависимостями
- Предупреждения о Pydantic v1

**Для использования текущей установки:**
```powershell
# Установите совместимую версию packaging
pip install "packaging>=23.2,<24.0"

# Проверьте работу (может быть нестабильной)
python -c "import crewai; print('CrewAI установлен')"
```

### Вариант 3: Дождаться обновления CrewAI

Следите за обновлениями CrewAI, которые добавят поддержку Python 3.14:
- GitHub: https://github.com/joaomdmoura/crewAI
- PyPI: https://pypi.org/project/crewai/

## Рекомендация

**Используйте Python 3.11 или 3.12** для стабильной работы с CrewAI. Это наиболее надежное решение.

## Проверка версии Python

```powershell
python --version
```

Если у вас установлено несколько версий Python:
```powershell
# Windows
py -3.11 --version
py -3.12 --version
py -3.14 --version
```
