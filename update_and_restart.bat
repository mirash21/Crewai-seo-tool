@echo off
echo Installing new dependencies...
cd /d "%~dp0"
call .venv\Scripts\activate.bat
pip install httpx beautifulsoup4
echo.
echo Starting API server...
python -m uvicorn src.api.fastapi_app:app --host 0.0.0.0 --port 8000 --reload
