@echo off
setlocal
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
pushd "%REPO_ROOT%"
python "%~dp0ios_web.py" %*
set "RESULT=%errorlevel%"
popd
if not "%RESULT%"=="0" echo Review the error above. No trust or firewall changes were made.
pause
exit /b %RESULT%
