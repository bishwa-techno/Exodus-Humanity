@echo off
setlocal
title Genesis science - Docker
python "%~dp0profile_launcher.py" container %*
set "RESULT=%errorlevel%"
if "%~1"=="" pause
exit /b %RESULT%
