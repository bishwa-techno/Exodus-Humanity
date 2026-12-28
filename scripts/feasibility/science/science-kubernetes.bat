@echo off
setlocal
title Genesis science - local Kubernetes
python "%~dp0profile_launcher.py" kubernetes %*
set "RESULT=%errorlevel%"
if "%~1"=="" pause
exit /b %RESULT%
