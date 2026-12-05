@echo off
call "%~dp0browser-visual.bat" --mode js %*
exit /b %errorlevel%
