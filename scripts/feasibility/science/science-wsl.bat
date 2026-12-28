@echo off
setlocal
title Genesis science - WSL
python "%~dp0profile_launcher.py" wsl %*
set "RESULT=%errorlevel%"
if "%~1"=="" pause
exit /b %RESULT%
