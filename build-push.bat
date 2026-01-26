@echo off
REM Build and push Docker images to Docker Hub

REM Settings
set DOCKERHUB_USERNAME=mirash2008
set IMAGE_NAME=crewai-seo-tool
set TAG=latest

REM Login to Docker Hub
echo Logging in to Docker Hub...
docker login

REM Build image
echo Building image: %DOCKERHUB_USERNAME%/%IMAGE_NAME%:%TAG%
docker build -t %DOCKERHUB_USERNAME%/%IMAGE_NAME%:%TAG% .

REM Tag with version (extract from git tag or use date)
for /f "tokens=1-3 delims= " %%a in ('date /t') do set VERSION=%%a-%%b
set VERSION=%VERSION: =-%
echo Version tag: %VERSION%
docker tag %DOCKERHUB_USERNAME%/%IMAGE_NAME%:%TAG% %DOCKERHUB_USERNAME%/%IMAGE_NAME%:%VERSION%

REM Push images
echo Pushing %TAG% tag...
docker push %DOCKERHUB_USERNAME%/%IMAGE_NAME%:%TAG%

echo Pushing version tag...
docker push %DOCKERHUB_USERNAME%/%IMAGE_NAME%:%VERSION%

echo ========================================
echo Successfully pushed to Docker Hub!
echo Image: %DOCKERHUB_USERNAME%/%IMAGE_NAME%
echo Tags: %TAG%, %VERSION%
echo ========================================

REM Show image info
docker images | findstr %IMAGE_NAME%
