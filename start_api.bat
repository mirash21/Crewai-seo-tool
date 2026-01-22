@echo off
echo Starting SEO Tool API Server...
cd /d "%~dp0"

REM Check if .venv exists
if not exist ".venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment .venv not found!
    echo Please create it first: python -m venv .venv
    pause
    exit /b 1
)

call .venv\Scripts\activate.bat
echo Python version:
python --version
echo.
echo Starting uvicorn on http://localhost:8000...
echo API will be available at: http://localhost:8000/api/v1
echo.
python -m uvicorn src.api.fastapi_app:app --host 0.0.0.0 --port 8000 --reload
pause
