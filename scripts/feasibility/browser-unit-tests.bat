@echo off
call "%~dp0browser-runner.bat" unit %*
exit /b %errorlevel%
