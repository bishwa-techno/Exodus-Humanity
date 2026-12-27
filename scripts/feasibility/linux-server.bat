@echo off
setlocal
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
python "%REPO_ROOT%\scripts\feasibility\wsl_server.py" %*
exit /b %errorlevel%
