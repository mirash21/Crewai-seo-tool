@echo off
cd /d "%~dp0"
echo Starting local HTTP server on port 8080...
echo.
echo IMPORTANT: Make sure API server is running!
echo Run start_api.bat in another terminal before using the web interface.
echo.
echo Open http://localhost:8080/index.html in your browser
echo.
python -m http.server 8080 --directory nginx
