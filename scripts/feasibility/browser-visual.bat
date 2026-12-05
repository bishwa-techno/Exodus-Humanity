@echo off
setlocal
title Genesis - interactive browser visual testing
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
pushd "%REPO_ROOT%"
where python.exe >nul 2>&1
if errorlevel 1 goto missing_python
python "%~dp0browser_visual.py" %*
set "RESULT=%errorlevel%"
popd
if "%RESULT%"=="0" exit /b 0
echo.
echo Visual testing could not start. Review the error above.
pause
exit /b %RESULT%
:missing_python
echo ERROR: Existing Python is required on PATH.
popd
pause
exit /b 1
