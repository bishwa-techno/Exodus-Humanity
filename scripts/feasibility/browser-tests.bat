@echo off
call "%~dp0browser-runner.bat" tests %*
exit /b %errorlevel%
