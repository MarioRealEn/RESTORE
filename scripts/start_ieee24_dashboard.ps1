[CmdletBinding()]
param(
    [ValidateRange(1024, 65535)]
    [int]$Port = 3000,
    [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"
$repositoryRoot = Split-Path -Parent $PSScriptRoot
$dashboardDirectory = Join-Path $repositoryRoot "dashboard"
$bundledRuntimeRoot = Join-Path $env:USERPROFILE ".cache\codex-runtimes\codex-primary-runtime\dependencies"
$bundledNodeDirectory = Join-Path $bundledRuntimeRoot "node\bin"
$bundledPnpm = Join-Path $bundledRuntimeRoot "bin\fallback\pnpm.cmd"

if ((Test-Path -LiteralPath $bundledNodeDirectory) -and (Test-Path -LiteralPath $bundledPnpm)) {
    $env:Path = "$bundledNodeDirectory;$env:Path"
    $pnpmCommand = $bundledPnpm
}
else {
    $nodeCommand = Get-Command node -ErrorAction SilentlyContinue
    $pnpmExecutable = Get-Command pnpm -ErrorAction SilentlyContinue
    if ($null -eq $nodeCommand -or $null -eq $pnpmExecutable) {
        throw "Node.js 22.13+ and pnpm are required when the Codex bundled runtime is unavailable."
    }
    $nodeMajorVersion = [int](& node -p "process.versions.node.split('.')[0]")
    if ($nodeMajorVersion -lt 22) {
        throw "Node.js 22.13 or newer is required; found $(& node --version)."
    }
    $pnpmCommand = $pnpmExecutable.Source
}

Push-Location $repositoryRoot
try {
    uv run python scripts/export_ieee24_dashboard_data.py

    Push-Location $dashboardDirectory
    try {
        if (-not $SkipInstall) {
            & $pnpmCommand install --frozen-lockfile
            if ($LASTEXITCODE -ne 0) {
                throw "Dashboard dependency installation failed."
            }
        }

        Write-Host "Opening the RESTORE dashboard at http://localhost:$Port"
        Write-Host "Press Ctrl+C to stop it."
        & $pnpmCommand dev -- --host localhost --port $Port
        if ($LASTEXITCODE -ne 0) {
            throw "Dashboard server exited with code $LASTEXITCODE."
        }
    }
    finally {
        Pop-Location
    }
}
finally {
    Pop-Location
}
