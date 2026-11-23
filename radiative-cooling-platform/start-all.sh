#!/usr/bin/env bash

set -Eeuo pipefail

#   MAIN_WORKERS=2 SURROGATE_WORKERS=4 ./start-all.sh

# ============================================================
# Radiative Cooling Platform Startup Script
#
# Startup order:
#   1. Activate the Python virtual environment
#   2. Start Redis
#   3. Start FastAPI
#   4. Start the Celery worker (+ Beat)
#   5. Start the frontend
#
# The browser will not be opened automatically.
# ============================================================

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

BACKEND_DIR="${PROJECT_ROOT}/backend"
FRONTEND_DIR="${PROJECT_ROOT}/frontend"
LOG_DIR="${PROJECT_ROOT}/logs"
PID_DIR="${PROJECT_ROOT}/.pids"

# FastAPI settings
BACKEND_APP="${BACKEND_APP:-app.main:app}"
BACKEND_HOST="${BACKEND_HOST:-127.0.0.1}"
BACKEND_PORT="${BACKEND_PORT:-8000}"

# Celery settings
CELERY_APP="${CELERY_APP:-app.worker.celery_app:celery_app}"
CELERY_CONCURRENCY="${CELERY_CONCURRENCY:-4}"
# Main worker: every queue except the long-running surrogate chunks.
# IMPORTANT: optimization queue must be included, otherwise optimization tasks stay in "queued"
CELERY_QUEUES="${CELERY_QUEUES:-default,global_standard,global_large,optimization}"

# Stage 13: dedicated workers for the surrogate queue (0 = disabled).
# Windows: number of separate solo processes for the main queues.
# Linux/macOS: ignored (one prefork worker with CELERY_CONCURRENCY is used).
SURROGATE_WORKERS="${SURROGATE_WORKERS:-2}"
MAIN_WORKERS="${MAIN_WORKERS:-3}"
SURROGATE_QUEUE="surrogate"

# Redis settings
REDIS_HOST="${REDIS_HOST:-127.0.0.1}"
REDIS_PORT="${REDIS_PORT:-6379}"
REDIS_CONTAINER_NAME="${REDIS_CONTAINER_NAME:-radiative-cooling-redis}"

# Common frontend development-server ports
FRONTEND_PORTS=(5173 3000 8080)

mkdir -p "${LOG_DIR}" "${PID_DIR}"

# ============================================================
# Output colors
# ============================================================

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

info() {
    echo -e "${CYAN}[INFO]${NC} $*"
}

success() {
    echo -e "${GREEN}[OK]${NC} $*"
}

warning() {
    echo -e "${YELLOW}[WARNING]${NC} $*"
}

error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

section() {
    echo
    echo "============================================================"
    echo "$*"
    echo "============================================================"
}

# ============================================================
# Detect the operating system
# ============================================================

UNAME="$(uname -s)"

case "${UNAME}" in
    Linux*)
        PLATFORM="linux"
        ;;
    Darwin*)
        PLATFORM="macos"
        ;;
    MINGW*|MSYS*|CYGWIN*)
        PLATFORM="windows-bash"
        ;;
    *)
        PLATFORM="unknown"
        ;;
esac

info "Detected platform: ${PLATFORM}"

# ============================================================
# Port utilities
# ============================================================

port_is_open() {
    local host="$1"
    local port="$2"

    python - "${host}" "${port}" <<'PY'
import socket
import sys

host = sys.argv[1]
port = int(sys.argv[2])

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(0.5)

try:
    sock.connect((host, port))
except OSError:
    sys.exit(1)
else:
    sys.exit(0)
finally:
    sock.close()
PY
}

wait_for_port() {
    local service_name="$1"
    local host="$2"
    local port="$3"
    local timeout="${4:-30}"

    info "Waiting for ${service_name} at ${host}:${port}"

    for ((i = 1; i <= timeout; i++)); do
        if port_is_open "${host}" "${port}"; then
            success "${service_name} is ready"
            return 0
        fi

        sleep 1
    done

    error "${service_name} did not open port ${port} within ${timeout} seconds"
    return 1
}

# ============================================================
# PID utilities
# ============================================================

save_pid() {
    local service="$1"
    local pid="$2"

    echo "${pid}" > "${PID_DIR}/${service}.pid"
}

process_is_running() {
    local pid="$1"

    [[ -n "${pid}" ]] && kill -0 "${pid}" 2>/dev/null
}

STARTED_WORKERS=()

start_celery_worker() {
    local service="$1"
    local queues="$2"
    local node="$3"
    local pool="$4"
    local concurrency="$5"
    shift 5

    local pid_file="${PID_DIR}/${service}.pid"

    if [[ -f "${pid_file}" ]]; then
        local old_pid
        old_pid="$(cat "${pid_file}" 2>/dev/null || true)"

        if process_is_running "${old_pid}"; then
            warning "${service} appears to be running with PID ${old_pid}; skipping"
            return 0
        fi

        rm -f "${pid_file}"
    fi

    (
        cd "${BACKEND_DIR}"

        exec python -m celery \
            -A "${CELERY_APP}" \
            worker \
            -Q "${queues}" \
            -n "${node}@%h" \
            --loglevel=info \
            --pool="${pool}" \
            --concurrency="${concurrency}" \
            "$@"
    ) > "${LOG_DIR}/${service}.log" 2>&1 &

    save_pid "${service}" "$!"
    STARTED_WORKERS+=("${service}")
}

verify_started_workers() {
    if (( ${#STARTED_WORKERS[@]} == 0 )); then
        return 0
    fi

    sleep 5

    local service pid
    for service in "${STARTED_WORKERS[@]}"; do
        pid="$(cat "${PID_DIR}/${service}.pid" 2>/dev/null || true)"

        if process_is_running "${pid}"; then
            success "${service} started with PID ${pid}"
        else
            error "${service} failed to start"
            tail -n 50 "${LOG_DIR}/${service}.log" || true
            rm -f "${PID_DIR}/${service}.pid"
            exit 1
        fi
    done

    STARTED_WORKERS=()
}

# ============================================================
# Validate the project structure
# ============================================================

section "Checking the project environment"

if [[ ! -d "${BACKEND_DIR}" ]]; then
    error "Backend directory not found: ${BACKEND_DIR}"
    exit 1
fi

if [[ ! -d "${FRONTEND_DIR}" ]]; then
    error "Frontend directory not found: ${FRONTEND_DIR}"
    exit 1
fi

if [[ ! -f "${FRONTEND_DIR}/package.json" ]]; then
    error "Frontend package.json not found: ${FRONTEND_DIR}/package.json"
    exit 1
fi

# ============================================================
# Activate the Python virtual environment
# ============================================================

section "Activating the Python virtual environment"

VENV_DIR="${BACKEND_DIR}/.venv"

if [[ -f "${VENV_DIR}/bin/activate" ]]; then
    # Linux, WSL2, and macOS
    VENV_ACTIVATE="${VENV_DIR}/bin/activate"
elif [[ -f "${VENV_DIR}/Scripts/activate" ]]; then
    # Windows Git Bash
    VENV_ACTIVATE="${VENV_DIR}/Scripts/activate"
else
    error "Python virtual environment not found: ${VENV_DIR}"

    echo
    echo "Create the virtual environment first:"
    echo
    echo "  cd \"${BACKEND_DIR}\""
    echo "  python -m venv .venv"
    echo
    echo "Linux, WSL2, or macOS:"
    echo "  source .venv/bin/activate"
    echo
    echo "Windows Git Bash:"
    echo "  source .venv/Scripts/activate"
    echo
    echo "Install the Python dependencies:"
    echo "  pip install -r requirements.txt"

    exit 1
fi

# shellcheck disable=SC1090
source "${VENV_ACTIVATE}"

success "Virtual environment activated: ${VIRTUAL_ENV:-${VENV_DIR}}"

if ! command -v python >/dev/null 2>&1; then
    error "Python was not found in the virtual environment"
    exit 1
fi

info "Python executable: $(command -v python)"
info "Python version: $(python --version 2>&1)"

# ============================================================
# Check required dependencies
# ============================================================

section "Checking dependencies"

if ! python -c "import uvicorn" >/dev/null 2>&1; then
    error "uvicorn is not installed in the virtual environment"
    echo
    echo "Install the backend dependencies with:"
    echo "  source \"${VENV_ACTIVATE}\""
    echo "  python -m pip install -r \"${BACKEND_DIR}/requirements.txt\""
    exit 1
fi

if ! python -c "import pandas, pyarrow, sklearn, joblib" >/dev/null 2>&1; then
    error "Stage 13 dependencies (pandas, pyarrow, scikit-learn, joblib) are missing"
    echo
    echo "Install the backend dependencies with:"
    echo "  source \"${VENV_ACTIVATE}\""
    echo "  python -m pip install -r \"${BACKEND_DIR}/requirements.txt\""
    exit 1
fi

if ! command -v npm >/dev/null 2>&1; then
    error "npm was not found. Install Node.js before starting the system."
    exit 1
fi

success "Required dependencies are available"

# ============================================================
# 1. Start Redis
# ============================================================

section "1/6 Starting Redis"

if port_is_open "${REDIS_HOST}" "${REDIS_PORT}"; then
    success "Redis is already running at ${REDIS_HOST}:${REDIS_PORT}"
else
    if command -v redis-server >/dev/null 2>&1; then
        info "Starting Redis with the local redis-server command"

        redis-server \
            --bind "${REDIS_HOST}" \
            --port "${REDIS_PORT}" \
            > "${LOG_DIR}/redis.log" 2>&1 &

        REDIS_PID=$!
        save_pid "redis" "${REDIS_PID}"

    elif command -v docker >/dev/null 2>&1; then
        info "Local redis-server was not found; starting Redis with Docker"

        EXISTING_CONTAINER="$(
            docker ps -a \
                --filter "name=^/${REDIS_CONTAINER_NAME}$" \
                --format '{{.Names}}' 2>/dev/null || true
        )"

        if [[ "${EXISTING_CONTAINER}" == "${REDIS_CONTAINER_NAME}" ]]; then
            docker start "${REDIS_CONTAINER_NAME}" >/dev/null
        else
            docker run \
                --name "${REDIS_CONTAINER_NAME}" \
                --detach \
                --publish "${REDIS_PORT}:6379" \
                redis:7-alpine >/dev/null
        fi
    else
        error "Neither redis-server nor Docker was found"
        echo
        echo "Install Redis or Docker before starting the system."
        echo "Expected Redis address: redis://${REDIS_HOST}:${REDIS_PORT}/0"
        exit 1
    fi

    if ! wait_for_port "Redis" "${REDIS_HOST}" "${REDIS_PORT}" 30; then
        if [[ -f "${LOG_DIR}/redis.log" ]]; then
            echo
            error "Recent Redis log output:"
            tail -n 50 "${LOG_DIR}/redis.log" || true
        fi

        exit 1
    fi
fi

# ============================================================
# 2. Start FastAPI
# ============================================================

section "Checking database migrations"

if (cd "${BACKEND_DIR}" && python -m alembic current 2>/dev/null | grep -q "(head)"); then
    success "Database schema is at the latest migration"
else
    warning "Database is not at the latest migration (or is unreachable)"
    warning "Run: cd backend && alembic upgrade head"
fi

section "2/6 Starting the FastAPI backend"

if port_is_open "${BACKEND_HOST}" "${BACKEND_PORT}"; then
    success "FastAPI is already running at http://${BACKEND_HOST}:${BACKEND_PORT}"
else
    info "Starting FastAPI application: ${BACKEND_APP}"

    (
        cd "${BACKEND_DIR}"

        exec python -m uvicorn "${BACKEND_APP}" \
            --reload \
            --host "${BACKEND_HOST}" \
            --port "${BACKEND_PORT}"
    ) > "${LOG_DIR}/backend.log" 2>&1 &

    BACKEND_PID=$!
    save_pid "backend" "${BACKEND_PID}"

    if ! wait_for_port \
        "FastAPI backend" \
        "${BACKEND_HOST}" \
        "${BACKEND_PORT}" \
        45; then

        echo
        error "FastAPI failed to start. Recent log output:"
        tail -n 50 "${LOG_DIR}/backend.log" || true
        exit 1
    fi
fi

# ============================================================
# 3. Start the Celery worker
# ============================================================

section "3/6 Starting the main Celery worker(s)"

info "Celery application: ${CELERY_APP}"
info "Celery queues: ${CELERY_QUEUES}"

if [[ "${PLATFORM}" == "windows-bash" ]]; then
    info "Windows: ${MAIN_WORKERS} separate solo processes (each runs one task at a time)"

    for ((n = 1; n <= MAIN_WORKERS; n++)); do
        # prefetch 1: an idle solo worker must not leave tasks reserved by a busy one
        start_celery_worker "celery-main${n}" "${CELERY_QUEUES}" "main${n}" \
            solo 1 --prefetch-multiplier=1
    done
else
    CELERY_POOL="${CELERY_POOL:-prefork}"
    info "Celery pool: ${CELERY_POOL}, concurrency: ${CELERY_CONCURRENCY}"

    start_celery_worker "celery-main1" "${CELERY_QUEUES}" "main1" \
        "${CELERY_POOL}" "${CELERY_CONCURRENCY}"
fi

verify_started_workers

# ============================================================
# 4. Start the Celery surrogate workers (Stage 13)
# ============================================================

section "4/6 Starting the Celery surrogate workers"

if (( SURROGATE_WORKERS <= 0 )); then
    warning "SURROGATE_WORKERS=0: surrogate datasets and training will stay queued"
elif [[ "${PLATFORM}" == "windows-bash" ]]; then
    for ((n = 1; n <= SURROGATE_WORKERS; n++)); do
        start_celery_worker "celery-surrogate${n}" "${SURROGATE_QUEUE}" "surrogate${n}" \
            solo 1 --prefetch-multiplier=1
    done
    verify_started_workers
else
    start_celery_worker "celery-surrogate1" "${SURROGATE_QUEUE}" "surrogate1" \
        prefork "${SURROGATE_WORKERS}" --prefetch-multiplier=1
    verify_started_workers
fi

# ============================================================
# 4. Start Celery Beat
# ============================================================

section "5/6 Starting Celery Beat"

if [[ -f "${PID_DIR}/celerybeat.pid" ]]; then
    OLD_BEAT_PID="$(cat "${PID_DIR}/celerybeat.pid" 2>/dev/null || true)"

    if process_is_running "${OLD_BEAT_PID}"; then
        warning "Celery Beat appears to be running with PID ${OLD_BEAT_PID}"
        warning "Run ./stop-all.sh before restarting it"
    else
        rm -f "${PID_DIR}/celerybeat.pid"
    fi
fi

if [[ ! -f "${PID_DIR}/celerybeat.pid" ]]; then
    info "Cleaning possible stale celerybeat-schedule files"
    rm -f "${BACKEND_DIR}"/celerybeat-schedule.* 2>/dev/null || true

    (
        cd "${BACKEND_DIR}"

        exec python -m celery \
            -A "${CELERY_APP}" \
            beat \
            --loglevel=info
    ) > "${LOG_DIR}/celerybeat.log" 2>&1 &

    BEAT_PID=$!
    save_pid "celerybeat" "${BEAT_PID}"

    sleep 3

    if process_is_running "${BEAT_PID}"; then
        success "Celery Beat started with PID ${BEAT_PID}"
    else
        error "Celery Beat failed to start"
        tail -n 50 "${LOG_DIR}/celerybeat.log" || true
        rm -f "${PID_DIR}/celerybeat.pid"
        exit 1
    fi
fi

# ============================================================
# 5. Install frontend dependencies and start the frontend
# ============================================================

section "6/6 Starting the frontend"

cd "${FRONTEND_DIR}"

if [[ ! -d "node_modules" ]]; then
    info "node_modules was not found; installing frontend dependencies"

    if [[ -f "pnpm-lock.yaml" ]] && command -v pnpm >/dev/null 2>&1; then
        pnpm install
    elif [[ -f "yarn.lock" ]] && command -v yarn >/dev/null 2>&1; then
        yarn install
    else
        npm install
    fi
fi

if [[ -f "pnpm-lock.yaml" ]] && command -v pnpm >/dev/null 2>&1; then
    FRONTEND_COMMAND=(pnpm dev)
elif [[ -f "yarn.lock" ]] && command -v yarn >/dev/null 2>&1; then
    FRONTEND_COMMAND=(yarn dev)
else
    FRONTEND_COMMAND=(npm run dev)
fi

info "Frontend command: ${FRONTEND_COMMAND[*]}"

"${FRONTEND_COMMAND[@]}" > "${LOG_DIR}/frontend.log" 2>&1 &

FRONTEND_PID=$!
save_pid "frontend" "${FRONTEND_PID}"

cd "${PROJECT_ROOT}"

# ============================================================
# Wait for the frontend
# ============================================================

section "Waiting for the frontend"

FRONTEND_URL=""

for ((i = 1; i <= 60; i++)); do
    for port in "${FRONTEND_PORTS[@]}"; do
        if port_is_open "127.0.0.1" "${port}"; then
            FRONTEND_URL="http://localhost:${port}"
            break 2
        fi
    done

    if ! process_is_running "${FRONTEND_PID}"; then
        error "The frontend process stopped unexpectedly"
        tail -n 50 "${LOG_DIR}/frontend.log" || true
        rm -f "${PID_DIR}/frontend.pid"
        exit 1
    fi

    sleep 1
done

# ============================================================
# Display startup information
# ============================================================

echo
echo -e "${GREEN}============================================================${NC}"
echo -e "${GREEN}System startup completed${NC}"
echo -e "${GREEN}============================================================${NC}"
echo
echo "Backend API:  http://localhost:${BACKEND_PORT}"
echo "API docs:     http://localhost:${BACKEND_PORT}/docs"

if [[ -n "${FRONTEND_URL}" ]]; then
    echo "Frontend:     ${FRONTEND_URL}"
else
    warning "The frontend port could not be detected automatically"
    echo "Check the frontend log: ${LOG_DIR}/frontend.log"
fi

echo
echo "Celery queues: ${CELERY_QUEUES}"
echo "Surrogate workers: ${SURROGATE_WORKERS} on queue ${SURROGATE_QUEUE}"
echo "Log directory: ${LOG_DIR}"
echo
echo "View the backend log:"
echo "  tail -f logs/backend.log"
echo
echo "View the Celery worker logs:"
echo "  tail -f logs/celery-main1.log"
echo "  tail -f logs/celery-surrogate1.log"
echo
echo "View the frontend log:"
echo "  tail -f logs/frontend.log"
echo
echo "Stop all services:"
echo "  ./stop-all.sh"
echo
