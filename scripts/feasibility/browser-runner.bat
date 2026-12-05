@echo off
setlocal
set "MODE=%~1"
set "NO_PAUSE=%~2"
set "RESULT=1"
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
pushd "%REPO_ROOT%\prototypes\rendering\web"
if errorlevel 1 exit /b 1
if "%MODE%"=="js" goto tools
if "%MODE%"=="wasm" goto tools
if "%MODE%"=="tests" goto tools
if "%MODE%"=="unit" goto tools
echo ERROR: Expected js, wasm, tests or unit.
goto finish

:tools
where node.exe >nul 2>&1
if errorlevel 1 goto missing_node
where npm.cmd >nul 2>&1
if errorlevel 1 goto missing_node
if "%MODE%"=="unit" goto unit
if not exist "node_modules\.bin\vite.cmd" goto missing_dependencies
if not exist "node_modules\react\package.json" goto missing_dependencies
if "%MODE%"=="js" goto js
if "%MODE%"=="tests" goto test_tools
goto wasm

:test_tools
if not exist "node_modules\.bin\tsc.cmd" goto missing_dependencies
if not exist "node_modules\.bin\playwright.cmd" goto missing_dependencies
goto wasm

:wasm
where wasm-pack.exe >nul 2>&1
if errorlevel 1 goto missing_wasm
where cargo.exe >nul 2>&1
if errorlevel 1 goto missing_wasm
set "RUSTUP_TOOLCHAIN=stable"
set "CARGO_NET_OFFLINE=true"
set "CARGO_TARGET_DIR=%REPO_ROOT%\.local\target-wasm"
echo Building Rust/WASM with existing cached tools and dependencies...
pushd "%REPO_ROOT%\prototypes\rendering\core"
call wasm-pack build --mode no-install --target web --release --no-opt --out-dir ../web/src/wasm -- --locked
set "BUILD_RESULT=%errorlevel%"
popd
if not "%BUILD_RESULT%"=="0" goto wasm_failed
if "%MODE%"=="tests" goto tests
echo Opening Rust/WASM at http://127.0.0.1:5173/?mode=wasm
echo Leave this window running. Press Ctrl+C to stop the server.
call npm.cmd run dev -- --port 5173 --strictPort --open "/?mode=wasm"
goto capture

:js
echo Opening JS WebGPU at http://127.0.0.1:5173/
echo Leave this window running. Press Ctrl+C to stop the server.
call npm.cmd run dev -- --port 5173 --strictPort --open "/"
goto capture

:unit
echo Running dependency-free scene and frame-counter unit tests...
call npm.cmd test
goto capture

:tests
set "GENESIS_EVIDENCE_DIR=%REPO_ROOT%\.local\browser-tests-%RANDOM%-%RANDOM%"
mkdir "%GENESIS_EVIDENCE_DIR%"
if errorlevel 1 goto finish
echo Evidence: %GENESIS_EVIDENCE_DIR%
echo Close any existing POC server on port 5173 before running these tests.
echo Playwright uses installed Google Chrome; no browser is downloaded here.
call npm.cmd run typecheck
if errorlevel 1 goto capture
call npm.cmd test
if errorlevel 1 goto capture
call npm.cmd run build
if errorlevel 1 goto capture
call npm.cmd run test:browser
goto capture

:missing_node
echo ERROR: Node.js and npm must be available on PATH.
echo The experimental environment used Node 24.11.1. No tools were installed.
goto finish

:missing_dependencies
echo BLOCKED: Browser POC dependencies are missing from node_modules.
echo Vite is needed to launch; TypeScript and Playwright are needed for full tests.
echo The TypeScript npm package was quarantined by antivirus in this session.
echo This launcher does not reinstall dependencies, restore quarantine or change antivirus.
echo Resolve that dependency issue through review before restoring the frontend environment.
echo You can still run browser-unit-tests.bat with the existing Node installation.
goto finish

:missing_wasm
echo ERROR: Existing wasm-pack and Rust tools are required for Rust/WASM.
echo No tools or dependencies were downloaded.
goto finish

:wasm_failed
echo ERROR: Rust/WASM build failed. Review the compiler output above.
echo Offline mode and --mode no-install prevent automatic dependency/helper downloads.
goto finish

:capture
set "RESULT=%errorlevel%"
if not "%RESULT%"=="0" echo ERROR: Command failed with exit code %RESULT%. See output above.

:finish
popd
if /I "%NO_PAUSE%"=="--no-pause" goto done
echo.
pause
:done
endlocal & exit /b %RESULT%
