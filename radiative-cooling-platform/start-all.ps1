#Requires -Version 5.1
[CmdletBinding()]
param(
    [int]$MainWorkers = $(if ($env:MAIN_WORKERS) { [int]$env:MAIN_WORKERS } else { 2 }),
    [int]$SurrogateWorkers = $(if ($env:SURROGATE_WORKERS) { [int]$env:SURROGATE_WORKERS } else { 2 }),
    [string]$BackendApp = $(if ($env:BACKEND_APP) { $env:BACKEND_APP } else { "app.main:app" }),
    [string]$BackendHost = $(if ($env:BACKEND_HOST) { $env:BACKEND_HOST } else { "127.0.0.1" }),
    [int]$BackendPort = $(if ($env:BACKEND_PORT) { [int]$env:BACKEND_PORT } else { 8000 }),
    [string]$CeleryApp = $(if ($env:CELERY_APP) { $env:CELERY_APP } else { "app.worker.celery_app" }),
    [string]$CeleryQueues = $(if ($env:CELERY_QUEUES) { $env:CELERY_QUEUES } else { "default,global_standard,global_large,optimization" }),
    [string]$SurrogateQueue = "surrogate",
    [switch]$RunMigrations
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# ============================================================
# Radiative Cooling Platform Startup Script (Windows PowerShell)
#
# Usage:
#   .\start-all.ps1
#   .\start-all.ps1 -MainWorkers 3 -SurrogateWorkers 4 -RunMigrations
# ============================================================

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$BackendDir = Join-Path $ProjectRoot "backend"
$FrontendDir = Join-Path $ProjectRoot "frontend"
$LogDir = Join-Path $ProjectRoot "logs"
$PidDir = Join-Path $ProjectRoot ".pids"
$ComposeFile = Join-Path $ProjectRoot "compose.yaml"
$PythonExe = Join-Path $BackendDir ".venv\Scripts\python.exe"

New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
New-Item -ItemType Directory -Force -Path $PidDir | Out-Null

function Write-Info([string]$Message) {
    Write-Host "[INFO] $Message" -ForegroundColor Cyan
}

function Write-Ok([string]$Message) {
    Write-Host "[OK] $Message" -ForegroundColor Green
}

function Write-WarnMsg([string]$Message) {
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

function Write-ErrMsg([string]$Message) {
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

function Write-Section([string]$Title) {
    Write-Host ""
    Write-Host "============================================================"
    Write-Host $Title
    Write-Host "============================================================"
}

function Test-TcpPort([string]$TargetHost, [int]$Port) {
    $client = New-Object System.Net.Sockets.TcpClient
    try {
        $async = $client.BeginConnect($TargetHost, $Port, $null, $null)
        if (-not $async.AsyncWaitHandle.WaitOne(500, $false)) {
            return $false
        }
        $client.EndConnect($async)
        return $true
    }
    catch {
        return $false
    }
    finally {
        $client.Close()
    }
}

function Wait-ForPort([string]$ServiceName, [string]$TargetHost, [int]$Port, [int]$TimeoutSeconds = 30) {
    Write-Info "Waiting for $ServiceName at ${TargetHost}:${Port}"
    for ($i = 1; $i -le $TimeoutSeconds; $i++) {
        if (Test-TcpPort -TargetHost $TargetHost -Port $Port) {
            Write-Ok "$ServiceName is ready"
            return $true
        }
        Start-Sleep -Seconds 1
    }
    Write-ErrMsg "$ServiceName did not open port $Port within $TimeoutSeconds seconds"
    return $false
}

function Save-ServicePid([string]$Service, [int]$ProcessId) {
    $pidPath = Join-Path $PidDir "$Service.pid"
    Set-Content -Path $pidPath -Value $ProcessId -Encoding ascii
}

function Test-ManagedProcess([int]$ProcessId) {
    if ($ProcessId -le 0) {
        return $false
    }
    $proc = Get-Process -Id $ProcessId -ErrorAction SilentlyContinue
    return ($null -ne $proc)
}

function Get-SavedPid([string]$Service) {
    $pidPath = Join-Path $PidDir "$Service.pid"
    if (-not (Test-Path $pidPath)) {
        return 0
    }
    $raw = (Get-Content -Path $pidPath -ErrorAction SilentlyContinue | Select-Object -First 1)
    $parsed = 0
    if ([int]::TryParse("$raw", [ref]$parsed)) {
        return $parsed
    }
    return 0
}

$StartedWorkers = New-Object System.Collections.Generic.List[string]

function Start-CelerySoloWorker([string]$Service, [string]$Queues, [string]$NodeName) {
    $existingPid = Get-SavedPid -Service $Service
    if ($existingPid -gt 0 -and (Test-ManagedProcess -ProcessId $existingPid)) {
        Write-WarnMsg "$Service appears to be running with PID $existingPid; skipping"
        return
    }

    $pidPath = Join-Path $PidDir "$Service.pid"
    if (Test-Path $pidPath) {
        Remove-Item -Force $pidPath
    }

    $outLog = Join-Path $LogDir "$Service.log"
    $errLog = Join-Path $LogDir "$Service.err.log"
    $argsList = @(
        "-m", "celery",
        "-A", $CeleryApp,
        "worker",
        "-Q", $Queues,
        "-n", "${NodeName}@%h",
        "--loglevel=info",
        "--pool=solo",
        "--concurrency=1",
        "--prefetch-multiplier=1"
    )

    $proc = Start-Process `
        -FilePath $PythonExe `
        -ArgumentList $argsList `
        -WorkingDirectory $BackendDir `
        -WindowStyle Hidden `
        -RedirectStandardOutput $outLog `
        -RedirectStandardError $errLog `
        -PassThru

    Save-ServicePid -Service $Service -ProcessId $proc.Id
    $StartedWorkers.Add($Service) | Out-Null
}

function Confirm-StartedWorkers() {
    if ($StartedWorkers.Count -eq 0) {
        return
    }
    Start-Sleep -Seconds 4
    foreach ($service in $StartedWorkers) {
        $procId = Get-SavedPid -Service $service
        if ($procId -gt 0 -and (Test-ManagedProcess -ProcessId $procId)) {
            Write-Ok "$service started with PID $procId"
        }
        else {
            Write-ErrMsg "$service failed to start"
            $errLog = Join-Path $LogDir "$service.err.log"
            $outLog = Join-Path $LogDir "$service.log"
            if (Test-Path $errLog) {
                Get-Content -Path $errLog -Tail 40 | Write-Host
            }
            if (Test-Path $outLog) {
                Get-Content -Path $outLog -Tail 40 | Write-Host
            }
            exit 1
        }
    }
    $StartedWorkers.Clear()
}

# ============================================================
# Validate environment and dependencies
# ============================================================

Write-Section "Checking the project environment"

if (-not (Test-Path $BackendDir)) {
    Write-ErrMsg "Backend directory not found: $BackendDir"
    exit 1
}
if (-not (Test-Path (Join-Path $FrontendDir "package.json"))) {
    Write-ErrMsg "Frontend package.json not found in $FrontendDir"
    exit 1
}
if (-not (Test-Path $PythonExe)) {
    Write-ErrMsg "Python virtual environment not found: $PythonExe"
    Write-Host "Create it first with:"
    Write-Host "  cd `"$BackendDir`""
    Write-Host "  python -m venv .venv"
    Write-Host "  .\.venv\Scripts\python.exe -m pip install -r requirements.txt"
    exit 1
}
if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
    Write-ErrMsg "npm was not found in PATH. Install Node.js 22+ before starting."
    exit 1
}

& $PythonExe -c "import uvicorn, celery, pandas, pyarrow, sklearn, joblib" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-ErrMsg "Required backend Python packages are missing in .venv."
    Write-Host "Run: `"$PythonExe`" -m pip install -r `"$BackendDir\requirements.txt`""
    exit 1
}
Write-Ok "Python virtual environment and dependencies verified"

# ============================================================
# 1/6 PostgreSQL and Redis
# ============================================================

Write-Section "1/6 Starting PostgreSQL and Redis"

$pgReady = Test-TcpPort -TargetHost "127.0.0.1" -Port 5432
$redisReady = Test-TcpPort -TargetHost "127.0.0.1" -Port 6379

if ($pgReady -and $redisReady) {
    Write-Ok "PostgreSQL (5432) and Redis (6379) are already running"
}
else {
    if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
        Write-ErrMsg "PostgreSQL or Redis is not running and Docker was not found."
        exit 1
    }
    if (-not (Test-Path $ComposeFile)) {
        Write-ErrMsg "compose.yaml not found at $ComposeFile"
        exit 1
    }
    Write-Info "Starting infrastructure containers with docker compose up -d"
    Push-Location $ProjectRoot
    try {
        docker compose up -d
        if ($LASTEXITCODE -ne 0) {
            Write-ErrMsg "docker compose up -d failed. Ensure Docker Desktop is running."
            exit 1
        }
    }
    finally {
        Pop-Location
    }
    if (-not (Wait-ForPort -ServiceName "PostgreSQL" -TargetHost "127.0.0.1" -Port 5432 -TimeoutSeconds 30)) {
        exit 1
    }
    if (-not (Wait-ForPort -ServiceName "Redis" -TargetHost "127.0.0.1" -Port 6379 -TimeoutSeconds 30)) {
        exit 1
    }
}

Write-Section "Checking database migrations"
Push-Location $BackendDir
try {
    if ($RunMigrations) {
        Write-Info "Applying Alembic migrations (upgrade head)"
        & $PythonExe -m alembic upgrade head
        if ($LASTEXITCODE -ne 0) {
            Write-ErrMsg "alembic upgrade head failed"
            exit 1
        }
    }
    $alembicOut = (& $PythonExe -m alembic current 2>&1 | Out-String)
    if ($alembicOut -match "\(head\)") {
        Write-Ok "Database schema is at the latest migration"
    }
    else {
        Write-WarnMsg "Database schema is not at head (or could not be verified)."
        Write-WarnMsg "Run: .\start-all.ps1 -RunMigrations   or   cd backend; .\.venv\Scripts\python.exe -m alembic upgrade head"
    }
}
finally {
    Pop-Location
}

# ============================================================
# 2/6 FastAPI Backend
# ============================================================

Write-Section "2/6 Starting the FastAPI backend"

if (Test-TcpPort -TargetHost $BackendHost -Port $BackendPort) {
    Write-Ok "FastAPI is already running at http://${BackendHost}:${BackendPort}"
}
else {
    $backendOut = Join-Path $LogDir "backend.log"
    $backendErr = Join-Path $LogDir "backend.err.log"
    $backendProc = Start-Process `
        -FilePath $PythonExe `
        -ArgumentList @("-m", "uvicorn", $BackendApp, "--reload", "--host", $BackendHost, "--port", "$BackendPort") `
        -WorkingDirectory $BackendDir `
        -WindowStyle Hidden `
        -RedirectStandardOutput $backendOut `
        -RedirectStandardError $backendErr `
        -PassThru

    Save-ServicePid -Service "backend" -ProcessId $backendProc.Id
    if (-not (Wait-ForPort -ServiceName "FastAPI backend" -TargetHost $BackendHost -Port $BackendPort -TimeoutSeconds 45)) {
        if (Test-Path $backendErr) {
            Get-Content -Path $backendErr -Tail 40 | Write-Host
        }
        exit 1
    }
}

# ============================================================
# 3/6 Main Celery Workers (all non-surrogate queues)
# ============================================================

Write-Section "3/6 Starting main Celery workers ($MainWorkers solo processes)"
Write-Info "Queues: $CeleryQueues"

for ($n = 1; $n -le $MainWorkers; $n++) {
    Start-CelerySoloWorker -Service "celery-main$n" -Queues $CeleryQueues -NodeName "main$n"
}
Confirm-StartedWorkers

# ============================================================
# 4/6 Surrogate Celery Workers (surrogate queue)
# ============================================================

Write-Section "4/6 Starting surrogate Celery workers ($SurrogateWorkers solo processes)"
if ($SurrogateWorkers -le 0) {
    Write-WarnMsg "SurrogateWorkers=0: surrogate datasets, training, screenings, and atlases will remain queued"
}
else {
    Write-Info "Queue: $SurrogateQueue"
    for ($n = 1; $n -le $SurrogateWorkers; $n++) {
        Start-CelerySoloWorker -Service "celery-surrogate$n" -Queues $SurrogateQueue -NodeName "surrogate$n"
    }
    Confirm-StartedWorkers
}

# ============================================================
# 5/6 Celery Beat (lease reapers, robustness driver, scheduled weather refresh)
# ============================================================

Write-Section "5/6 Starting Celery Beat"
$beatPid = Get-SavedPid -Service "celerybeat"
if ($beatPid -gt 0 -and (Test-ManagedProcess -ProcessId $beatPid)) {
    Write-WarnMsg "Celery Beat appears to be running with PID $beatPid; skipping"
}
else {
    Get-ChildItem -Path $BackendDir -Filter "celerybeat-schedule*" -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
    $beatOut = Join-Path $LogDir "celerybeat.log"
    $beatErr = Join-Path $LogDir "celerybeat.err.log"
    $beatProc = Start-Process `
        -FilePath $PythonExe `
        -ArgumentList @("-m", "celery", "-A", $CeleryApp, "beat", "--loglevel=info") `
        -WorkingDirectory $BackendDir `
        -WindowStyle Hidden `
        -RedirectStandardOutput $beatOut `
        -RedirectStandardError $beatErr `
        -PassThru

    Save-ServicePid -Service "celerybeat" -ProcessId $beatProc.Id
    Start-Sleep -Seconds 3
    if (Test-ManagedProcess -ProcessId $beatProc.Id) {
        Write-Ok "Celery Beat started with PID $($beatProc.Id)"
    }
    else {
        Write-ErrMsg "Celery Beat failed to start"
        if (Test-Path $beatErr) {
            Get-Content -Path $beatErr -Tail 40 | Write-Host
        }
        exit 1
    }
}

# ============================================================
# 6/6 Next.js Frontend
# ============================================================

Write-Section "6/6 Starting the Next.js frontend"

if (-not (Test-Path (Join-Path $FrontendDir "node_modules"))) {
    Write-Info "node_modules not found; installing frontend dependencies with npm ci"
    Push-Location $FrontendDir
    try {
        npm ci
        if ($LASTEXITCODE -ne 0) {
            Write-ErrMsg "npm ci failed"
            exit 1
        }
    }
    finally {
        Pop-Location
    }
}

$frontendUrl = ""
if (Test-TcpPort -TargetHost "127.0.0.1" -Port 3000) {
    Write-Ok "Frontend is already running on http://localhost:3000"
    $frontendUrl = "http://localhost:3000"
}
else {
    $frontOut = Join-Path $LogDir "frontend.log"
    $frontErr = Join-Path $LogDir "frontend.err.log"
    $frontProc = Start-Process `
        -FilePath "cmd.exe" `
        -ArgumentList @("/c", "npm run dev") `
        -WorkingDirectory $FrontendDir `
        -WindowStyle Hidden `
        -RedirectStandardOutput $frontOut `
        -RedirectStandardError $frontErr `
        -PassThru

    Save-ServicePid -Service "frontend" -ProcessId $frontProc.Id
    for ($i = 1; $i -le 60; $i++) {
        foreach ($port in @(3000, 5173, 8080)) {
            if (Test-TcpPort -TargetHost "127.0.0.1" -Port $port) {
                $frontendUrl = "http://localhost:$port"
                break
            }
        }
        if ($frontendUrl) {
            break
        }
        if (-not (Test-ManagedProcess -ProcessId $frontProc.Id)) {
            Write-ErrMsg "Frontend process exited unexpectedly"
            if (Test-Path $frontErr) {
                Get-Content -Path $frontErr -Tail 40 | Write-Host
            }
            exit 1
        }
        Start-Sleep -Seconds 1
    }
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "System startup completed" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Backend API:        http://${BackendHost}:${BackendPort}"
Write-Host "Swagger UI:         http://${BackendHost}:${BackendPort}/docs"
if ($frontendUrl) {
    Write-Host "Frontend UI:        $frontendUrl"
}
else {
    Write-WarnMsg "Frontend port was not detected automatically. Check $LogDir\frontend.log"
}
Write-Host "Main Celery queues: $CeleryQueues ($MainWorkers workers)"
Write-Host "Surrogate queue:    $SurrogateQueue ($SurrogateWorkers workers)"
Write-Host "Logs directory:     $LogDir"
Write-Host ""
Write-Host "Stop all managed processes:"
Write-Host "  .\stop-all.ps1"
Write-Host ""
