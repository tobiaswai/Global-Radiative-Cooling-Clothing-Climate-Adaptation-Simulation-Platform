#Requires -Version 5.1
[CmdletBinding()]
param(
    [switch]$StopDocker
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Continue"

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$PidDir = Join-Path $ProjectRoot ".pids"

function Stop-ManagedService([string]$Service) {
    $pidPath = Join-Path $PidDir "$Service.pid"
    if (-not (Test-Path $pidPath)) {
        Write-Host "${Service}: no PID file found" -ForegroundColor Yellow
        return
    }

    $raw = (Get-Content -Path $pidPath -ErrorAction SilentlyContinue | Select-Object -First 1)
    $procId = 0
    if (-not [int]::TryParse("$raw", [ref]$procId) -or $procId -le 0) {
        Remove-Item -Force $pidPath -ErrorAction SilentlyContinue
        return
    }

    $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
    if ($null -eq $proc) {
        Write-Host "${Service}: process $procId is not running" -ForegroundColor Yellow
        Remove-Item -Force $pidPath -ErrorAction SilentlyContinue
        return
    }

    Write-Host "Stopping $Service (PID $procId)..."
    & taskkill /F /T /PID $procId >$null 2>&1
    Remove-Item -Force $pidPath -ErrorAction SilentlyContinue
    Write-Host "$Service stopped" -ForegroundColor Green
}

function Stop-ManagedPattern([string]$Pattern) {
    if (-not (Test-Path $PidDir)) {
        return
    }
    $files = Get-ChildItem -Path $PidDir -Filter "$Pattern.pid" -ErrorAction SilentlyContinue
    foreach ($file in $files) {
        $serviceName = [System.IO.Path]::GetFileNameWithoutExtension($file.Name)
        Stop-ManagedService -Service $serviceName
    }
}

Write-Host "============================================================"
Write-Host "Stopping the Radiative Cooling Platform"
Write-Host "============================================================"

Stop-ManagedService -Service "frontend"
Stop-ManagedService -Service "celerybeat"
Stop-ManagedPattern -Pattern "celery-surrogate*"
Stop-ManagedPattern -Pattern "celery-main*"
if (Test-Path (Join-Path $PidDir "celery.pid")) {
    Stop-ManagedService -Service "celery"
}
Stop-ManagedService -Service "backend"

if ($StopDocker -and (Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host "Stopping Docker Compose containers (preserving volumes)..."
    Push-Location $ProjectRoot
    try {
        docker compose down
    }
    finally {
        Pop-Location
    }
}

foreach ($port in @(8000, 3000, 5173, 8080)) {
    $connections = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
    if ($connections) {
        $pids = ($connections | Select-Object -ExpandProperty OwningProcess -Unique) -join ", "
        Write-Host "Port $port is still listening (PID: $pids). Stop manually with: taskkill /F /T /PID <PID>" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "All managed application processes have been stopped." -ForegroundColor Green
