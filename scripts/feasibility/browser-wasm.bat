@echo off
call "%~dp0browser-visual.bat" --mode wasm %*
exit /b %errorlevel%
