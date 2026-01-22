@echo off
echo Starting HTTP server for web interface...
echo Opening browser at http://localhost:8080
echo.
echo Press Ctrl+C to stop the server
echo.

cd /d %~dp0
python -m http.server 8080

start http://localhost:8080/index.html
