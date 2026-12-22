#!/usr/bin/env bash
set -euo pipefail

main() {
  local target_ref="${1:-origin/main}"
  local current_ip="${2:-}"
  local repo_dir="/opt/rc-platform"
  local platform_dir="${repo_dir}/radiative-cooling-platform"
  local env_file="${platform_dir}/.env.prod"

  if [[ ! -d "${repo_dir}/.git" ]]; then
    echo "ERROR: ${repo_dir} is not initialized as a Git repository." >&2
    exit 1
  fi

  if [[ ! -f "${env_file}" ]]; then
    echo "ERROR: Missing ${env_file}; aborting deployment to protect secrets." >&2
    exit 1
  fi

  cd "${repo_dir}"
  echo "[Deploy 1/5] Syncing repository to ${target_ref}..."
  if [[ "${target_ref}" == "origin/main" || "${target_ref}" == "main" ]]; then
    git fetch --depth=1 origin main
    git checkout -f -B main FETCH_HEAD
  else
    git fetch --depth=1 origin "${target_ref}"
    git checkout -f FETCH_HEAD
  fi

  local deployed_sha
  deployed_sha="$(git rev-parse --short HEAD)"
  echo "Checked out commit: ${deployed_sha}"

  cd "${platform_dir}"

  if [[ -z "${current_ip}" ]]; then
    current_ip="$(curl -fsS -H 'Metadata-Flavor: Google' \
      http://metadata.google.internal/computeMetadata/v1/instance/network-interfaces/0/access-configs/0/external-ip 2>/dev/null || true)"
  fi

  if [[ -n "${current_ip}" ]] && grep -q '^SITE_ADDRESS=:80' "${env_file}"; then
    echo "[Deploy 2/5] Syncing FRONTEND_ORIGIN and CORS_ORIGINS to http://${current_ip}..."
    sed -i "s|^FRONTEND_ORIGIN=.*|FRONTEND_ORIGIN=http://${current_ip}|" "${env_file}"
    sed -i "s|^CORS_ORIGINS=.*|CORS_ORIGINS=http://${current_ip}|" "${env_file}"
  else
    echo "[Deploy 2/5] Preserving custom domain origin settings in .env.prod..."
  fi
  chmod 600 "${env_file}"

  echo "[Deploy 3/5] Rebuilding and restarting containers (preserving Docker volumes)..."
  sudo docker compose --env-file "${env_file}" -f compose.gce.yaml up -d --build --remove-orphans

  echo "[Deploy 4/5] Waiting for internal health check via Caddy (:80)..."
  local healthy=0
  for _ in $(seq 1 30); do
    if curl -fsS http://127.0.0.1/api/v1/health >/dev/null 2>&1; then
      healthy=1
      break
    fi
    sleep 2
  done

  if [[ "${healthy}" -ne 1 ]]; then
    echo "ERROR: Health check failed after 60s. Recent API logs:" >&2
    sudo docker compose --env-file "${env_file}" -f compose.gce.yaml logs --tail=80 api >&2
    exit 1
  fi

  echo "[Deploy 5/5] Pruning dangling Docker image layers..."
  sudo docker image prune -f >/dev/null 2>&1 || true
  sudo docker compose --env-file "${env_file}" -f compose.gce.yaml ps
  echo "DEPLOY_SUCCESS sha=${deployed_sha} ip=${current_ip}"
}

main "$@"
