@echo off
setlocal
python "%~dp0bridge.py" run %*
exit /b %errorlevel%
