@echo off
setlocal
python "%~dp0bridge.py" status %*
exit /b %errorlevel%
