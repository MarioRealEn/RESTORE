param(
    [ValidateRange(1, 65535)]
    [int]$Port = 5000
)

$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Push-Location $repositoryRoot

try {
    uv run mlflow server `
        --backend-store-uri "sqlite:///mlflow.db" `
        --default-artifact-root "./mlartifacts" `
        --host "127.0.0.1" `
        --port $Port
}
finally {
    Pop-Location
}
