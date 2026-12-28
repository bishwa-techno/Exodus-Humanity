@echo off
setlocal
python "%~dp0bridge.py" test %*
exit /b %errorlevel%
