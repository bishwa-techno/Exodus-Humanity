@echo off
setlocal
python "%~dp0bridge.py" start %*
exit /b %errorlevel%
