# Скрипт для исправления ошибок сборки пакетов на Windows
# Использование: .\fix_build_errors.ps1

Write-Host "Проверка версии Python..." -ForegroundColor Cyan
$pythonVersion = .\venv\Scripts\python.exe --version
Write-Host "Версия Python: $pythonVersion" -ForegroundColor Yellow

if ($pythonVersion -match "3\.14") {
    Write-Host "`n⚠ ВНИМАНИЕ: Python 3.14 может иметь проблемы совместимости с некоторыми пакетами!" -ForegroundColor Yellow
    Write-Host "Рекомендуется использовать Python 3.11 или 3.12 для CrewAI." -ForegroundColor Yellow
    Write-Host "См. PYTHON_VERSION_ISSUE.md для подробностей.`n" -ForegroundColor Yellow
}

Write-Host "Очистка кэша pip..." -ForegroundColor Cyan
.\venv\Scripts\pip.exe cache purge

Write-Host "`nОбновление pip, setuptools и wheel..." -ForegroundColor Cyan
.\venv\Scripts\pip.exe install --upgrade pip setuptools wheel --no-cache-dir

Write-Host "`nУстановка regex и tiktoken (только бинарные пакеты, без кэша)..." -ForegroundColor Cyan
.\venv\Scripts\pip.exe install --only-binary :all: --no-cache-dir regex tiktoken

if ($LASTEXITCODE -ne 0) {
    Write-Host "`nОшибка при установке. Попытка переустановки..." -ForegroundColor Yellow
    .\venv\Scripts\pip.exe uninstall -y regex tiktoken
    .\venv\Scripts\pip.exe install --only-binary :all: --no-cache-dir regex tiktoken
}

Write-Host "`nПроверка установленных пакетов..." -ForegroundColor Cyan
try {
    .\venv\Scripts\python.exe -c "import regex; import tiktoken; print('✓ regex и tiktoken успешно установлены и работают')"
    Write-Host "`nГотово!" -ForegroundColor Green
} catch {
    Write-Host "`nОшибка при проверке пакетов!" -ForegroundColor Red
    exit 1
}
