param([switch]$InstallProjectDependencies)
$ErrorActionPreference='Stop'
$repoRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$science = Join-Path $repoRoot 'prototypes/platform-feasibility/science'
$web = Join-Path $repoRoot 'prototypes/rendering/web'
$python = Join-Path $science '.venv/Scripts/python.exe'
Write-Output 'Requires existing approved Rust 1.91.1 + rustfmt/clippy + wasm target, Node 24.11.1, Python 3.11.9, .NET 10.0.401; installs no system tools.'
if (-not $InstallProjectDependencies) {
    Write-Output 'Dry run. With -InstallProjectDependencies: create isolated Python venv; install locked Python packages; npm ci --ignore-scripts. No SDK licenses accepted.'
    exit 0
}
$env:NODE_OPTIONS='--use-system-ca'
if(-not (Test-Path -LiteralPath $python)){ & python -m venv (Join-Path $science '.venv'); if($LASTEXITCODE -ne 0){throw 'venv failed'} }
& $python -m pip install --use-feature=truststore -r (Join-Path $science 'requirements-lock.txt')
if($LASTEXITCODE -ne 0){throw 'Python dependency installation failed'}
Push-Location $web
try { & npm.cmd ci --ignore-scripts; if($LASTEXITCODE -ne 0){throw 'npm ci failed'} } finally {Pop-Location}
