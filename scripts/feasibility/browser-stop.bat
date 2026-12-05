@echo off
setlocal
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
pushd "%REPO_ROOT%"
python "%~dp0browser_visual.py" --stop
set "RESULT=%errorlevel%"
popd
echo.
pause
exit /b %RESULT%
