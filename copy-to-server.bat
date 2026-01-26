@echo off
REM Копирование Docker образа на сервер

REM Настройки сервера
set SERVER_HOST=your-server.com
set SERVER_USER=root
set SERVER_PATH=/tmp
set IMAGE_NAME=mirash21/crewai-seo-tool:latest
set TAR_FILE=crewai-seo-tool.tar

echo Saving Docker image to file...
docker save %IMAGE_NAME% -o %TAR_FILE%

echo Compressing...
powershell -Command "Compress-Archive -Path %TAR_FILE% -DestinationPath %TAR_FILE%.zip -Force"

echo Copying to server...
scp %TAR_FILE%.zip %SERVER_USER%@%SERVER_HOST%:%SERVER_PATH%/

echo Cleaning up local files...
del %TAR_FILE%
del %TAR_FILE%.zip

echo ========================================
echo Image copied to server!
echo Run on server:
echo   unzip %TAR_FILE%.zip
echo   docker load -i %TAR_FILE%
echo   docker run -d -p 8000:8000 --env-file .env %IMAGE_NAME%
echo ========================================
