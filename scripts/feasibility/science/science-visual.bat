@echo off
setlocal
python "%~dp0bridge.py" visual %*
exit /b %errorlevel%
