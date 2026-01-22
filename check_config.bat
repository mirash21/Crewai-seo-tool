@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat
echo Checking configuration...
python -c "import os; print('OPENAI_API_BASE:', os.getenv('OPENAI_API_BASE', 'NOT SET')); print('OPENAI_API_KEY:', os.getenv('OPENAI_API_KEY', 'NOT SET')[:10] + '...' if os.getenv('OPENAI_API_KEY') else 'NOT SET')"
echo.
echo Starting API server...
python -m uvicorn src.api.fastapi_app:app --host 0.0.0.0 --port 8000 --reload
