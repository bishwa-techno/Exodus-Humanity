@echo off
setlocal
title Genesis 01D - Expo Go WebView probe
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
pushd "%REPO_ROOT%\prototypes\rendering\expo"
if not exist node_modules\.bin\expo.cmd goto missing
set "NODE_OPTIONS=--use-system-ca"
set "EXPO_NO_TELEMETRY=1"
echo Requires approved Metro LAN access on port 8081 and the same Expo account in CLI/Expo Go.
echo Scan the Metro QR in the iOS Camera/Expo workflow. Enter the approved HTTPS scene origin in the native probe.
echo Ctrl+C stops Metro. No tunnel or cloud/native build is started.
call node_modules\.bin\expo.cmd start --go --lan --port 8081
set "RESULT=%errorlevel%"
popd
pause
exit /b %RESULT%
:missing
echo BLOCKED: Reviewed Expo dependencies are missing. Read the probe README; no packages installed automatically.
popd
pause
exit /b 1
