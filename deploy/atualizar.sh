#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# Atualizacao rapida em producao - Andromeda Studio 3D
# Uso: sudo bash /var/www/andromeda-studio/deploy/atualizar.sh
# ==============================================================================

APP_DIR="${APP_DIR:-/var/www/andromeda-studio}"
BRANCH="${BRANCH:-main}"

if [[ "${EUID}" -ne 0 ]]; then
  echo "Execute como root: sudo bash ${APP_DIR}/deploy/atualizar.sh"
  exit 1
fi

echo "==> Atualizando codigo do repositorio (${BRANCH})..."
git config --global --add safe.directory "${APP_DIR}" || true
git -C "${APP_DIR}" fetch --all --prune
git -C "${APP_DIR}" checkout "${BRANCH}"
git -C "${APP_DIR}" pull --ff-only origin "${BRANCH}"

echo "==> Atualizando dependencias Python..."
"${APP_DIR}/.venv/bin/pip" install --no-cache-dir -r "${APP_DIR}/requirements.txt"

echo "==> Aplicando migracoes e coletando arquivos estaticos..."
cd "${APP_DIR}"
"${APP_DIR}/.venv/bin/python" manage.py migrate --noinput
"${APP_DIR}/.venv/bin/python" manage.py collectstatic --noinput

chown -R www-data:www-data "${APP_DIR}"
chmod -R 755 "${APP_DIR}/staticfiles" "${APP_DIR}/media"

echo "==> Reiniciando Gunicorn e Nginx..."
systemctl restart andromeda
systemctl reload nginx

echo "==> Status do servico:"
systemctl is-active andromeda nginx
echo "Atualizacao concluida!"
