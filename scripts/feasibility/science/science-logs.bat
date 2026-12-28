@echo off
setlocal
python "%~dp0bridge.py" logs %*
exit /b %errorlevel%
