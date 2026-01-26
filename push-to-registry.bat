@echo off
REM Публикация образа в частный реестр на сервере

REM Настройки
set REGISTRY_HOST=your-server.com:5000
set IMAGE_NAME=crewai-seo-tool
set TAG=latest

echo Tagging image for registry...
docker tag mirash21/%IMAGE_NAME%:%TAG% %REGISTRY_HOST%/%IMAGE_NAME%:%TAG%

echo Pushing to private registry...
docker push %REGISTRY_HOST%/%IMAGE_NAME%:%TAG%

echo ========================================
echo Image published to registry!
echo On server run:
echo   docker pull %REGISTRY_HOST%/%IMAGE_NAME%:%TAG%
echo   docker run -d -p 8000:8000 --env-file .env %REGISTRY_HOST%/%IMAGE_NAME%:%TAG%
echo ========================================

REM Web UI доступен по адресу:
REM http://your-server.com:8081
