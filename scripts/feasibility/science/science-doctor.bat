@echo off
setlocal
python "%~dp0bridge.py" doctor %*
exit /b %errorlevel%
