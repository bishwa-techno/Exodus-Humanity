@echo off
setlocal
python "%~dp0bridge.py" stop %*
exit /b %errorlevel%
