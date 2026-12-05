@echo off
setlocal
title Genesis - Android emulator visual testing
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
pushd "%REPO_ROOT%"
where python.exe >nul 2>&1
if errorlevel 1 goto missing_python
python "%~dp0android_visual.py" %*
set "RESULT=%errorlevel%"
popd
echo.
if not "%RESULT%"=="0" echo Visual launch failed. Review the error above.
if "%RESULT%"=="0" echo The app is ready in the emulator. Closing this console leaves the emulator running.
pause
exit /b %RESULT%
:missing_python
echo ERROR: Existing Python is required on PATH.
popd
pause
exit /b 1
