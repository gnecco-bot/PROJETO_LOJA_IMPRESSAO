#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# Deploy 100% automatizado - Andromedas Studio 3D (Django + Gunicorn + Nginx)
# Otimizado para Google Cloud Compute Engine e2-micro (1 GB RAM / 30 GB disco)
# ==============================================================================

REPO_URL="${REPO_URL:-https://github.com/gnecco-bot/PROJETO_LOJA_IMPRESSAO.git}"
APP_DIR="${APP_DIR:-/var/www/andromeda-studio}"
BRANCH="${BRANCH:-main}"
DOMAIN="${DOMAIN:-}"
EMAIL="${EMAIL:-}"
ADMIN_USER="${ADMIN_USER:-}"
ADMIN_EMAIL="${ADMIN_EMAIL:-admin@andromedastudio.com}"
ADMIN_PASS="${ADMIN_PASS:-}"
SWAP_SIZE="${SWAP_SIZE:-2G}"

if [[ "${EUID}" -ne 0 ]]; then
  echo "Execute como root: sudo bash deploy/deploy_e2_micro.sh"
  exit 1
fi

echo "==> [1/8] Configurando memoria Swap (${SWAP_SIZE}) para estabilidade na e2-micro..."
if ! swapon --show | grep -q "/swapfile"; then
  fallocate -l "${SWAP_SIZE}" /swapfile || dd if=/dev/zero of=/swapfile bs=1M count=2048
  chmod 600 /swapfile
  mkswap /swapfile
  swapon /swapfile
  if ! grep -q "^/swapfile " /etc/fstab; then
    echo "/swapfile none swap sw 0 0" >> /etc/fstab
  fi
  sysctl vm.swappiness=10 >/dev/null 2>&1 || true
  if ! grep -q "^vm.swappiness=" /etc/sysctl.conf; then
    echo "vm.swappiness=10" >> /etc/sysctl.conf
  fi
fi

echo "==> [2/8] Instalando pacotes do sistema (Python, Nginx, Git, Certbot)..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install -y \
  python3 \
  python3-venv \
  python3-pip \
  git \
  nginx \
  curl \
  certbot \
  python3-certbot-nginx

echo "==> [3/8] Clonando ou atualizando repositorio em ${APP_DIR}..."
mkdir -p "$(dirname "${APP_DIR}")"
git config --global --add safe.directory "${APP_DIR}" || true
if [[ -d "${APP_DIR}/.git" ]]; then
  git -C "${APP_DIR}" fetch --all --prune
  git -C "${APP_DIR}" checkout "${BRANCH}"
  git -C "${APP_DIR}" pull --ff-only origin "${BRANCH}"
else
  git clone --branch "${BRANCH}" "${REPO_URL}" "${APP_DIR}"
fi

echo "==> [4/8] Criando ambiente virtual Python e instalando dependencias..."
python3 -m venv "${APP_DIR}/.venv"
"${APP_DIR}/.venv/bin/pip" install --upgrade pip wheel
"${APP_DIR}/.venv/bin/pip" install --no-cache-dir -r "${APP_DIR}/requirements.txt"

echo "==> [5/8] Detectando IP externo da VM e gerando arquivo .env..."
EXTERNAL_IP="$(curl -fsS --max-time 3 -H 'Metadata-Flavor: Google' \
  http://metadata.google.internal/computeMetadata/v1/instance/network-interfaces/0/access-configs/0/external-ip 2>/dev/null || true)"
if [[ -z "${EXTERNAL_IP}" ]]; then
  EXTERNAL_IP="$(curl -fsS --max-time 5 https://ifconfig.me 2>/dev/null || echo '127.0.0.1')"
fi

ALLOWED_HOSTS="127.0.0.1,localhost,${EXTERNAL_IP}"
CSRF_ORIGINS="http://${EXTERNAL_IP}"
if [[ -n "${DOMAIN}" ]]; then
  ALLOWED_HOSTS="${ALLOWED_HOSTS},${DOMAIN},www.${DOMAIN}"
  CSRF_ORIGINS="${CSRF_ORIGINS},http://${DOMAIN},https://${DOMAIN},http://www.${DOMAIN},https://www.${DOMAIN}"
fi

if [[ ! -f "${APP_DIR}/.env" ]]; then
  SECRET_KEY="$("${APP_DIR}/.venv/bin/python" -c 'import secrets; print(secrets.token_urlsafe(50))')"
  cat > "${APP_DIR}/.env" <<EOF
DJANGO_SECRET_KEY=${SECRET_KEY}
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=${ALLOWED_HOSTS}
DJANGO_CSRF_TRUSTED_ORIGINS=${CSRF_ORIGINS}
EOF
  chmod 640 "${APP_DIR}/.env"
else
  echo "    .env ja existe; mantendo configuracao atual."
fi

echo "==> [6/8] Executando migracoes, populando catalogo (52 produtos) e coletando estaticos..."
cd "${APP_DIR}"
"${APP_DIR}/.venv/bin/python" manage.py migrate --noinput
"${APP_DIR}/.venv/bin/python" manage.py popular_loja
"${APP_DIR}/.venv/bin/python" manage.py collectstatic --noinput

if [[ -n "${ADMIN_USER}" && -n "${ADMIN_PASS}" ]]; then
  echo "    Criando/atualizando superusuario '${ADMIN_USER}'..."
  DJANGO_SUPERUSER_USERNAME="${ADMIN_USER}" \
  DJANGO_SUPERUSER_EMAIL="${ADMIN_EMAIL}" \
  DJANGO_SUPERUSER_PASSWORD="${ADMIN_PASS}" \
  "${APP_DIR}/.venv/bin/python" manage.py createsuperuser --noinput || true
fi

mkdir -p "${APP_DIR}/media"
chown -R www-data:www-data "${APP_DIR}"
chmod -R 755 "${APP_DIR}/staticfiles" "${APP_DIR}/media"

echo "==> [7/8] Configurando servico systemd (Gunicorn otimizado para 1 GB RAM)..."
cat > /etc/systemd/system/andromeda.service <<EOF
[Unit]
Description=Andromeda Studio 3D - Gunicorn Django Server
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=${APP_DIR}
RuntimeDirectory=andromeda
EnvironmentFile=${APP_DIR}/.env
ExecStart=${APP_DIR}/.venv/bin/gunicorn \\
    --workers 2 \\
    --threads 2 \\
    --timeout 60 \\
    --max-requests 500 \\
    --max-requests-jitter 50 \\
    --access-logfile - \\
    --error-logfile - \\
    --bind unix:/run/andromeda/gunicorn.sock \\
    LOJA_IMPRESSAO.wsgi:application
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable andromeda
systemctl restart andromeda

echo "==> [8/8] Configurando Nginx como proxy reverso..."
SERVER_NAME="${EXTERNAL_IP} _"
if [[ -n "${DOMAIN}" ]]; then
  SERVER_NAME="${DOMAIN} www.${DOMAIN} ${EXTERNAL_IP}"
fi

cat > /etc/nginx/sites-available/andromeda <<EOF
server {
    listen 80;
    server_name ${SERVER_NAME};

    client_max_body_size 20M;

    gzip on;
    gzip_vary on;
    gzip_min_length 1024;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml image/svg+xml;

    location = /favicon.ico {
        access_log off;
        log_not_found off;
    }

    location /static/ {
        alias ${APP_DIR}/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /media/ {
        alias ${APP_DIR}/media/;
        expires 7d;
        add_header Cache-Control "public";
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/andromeda/gunicorn.sock;
        proxy_read_timeout 60s;
    }
}
EOF

ln -sf /etc/nginx/sites-available/andromeda /etc/nginx/sites-enabled/andromeda
rm -f /etc/nginx/sites-enabled/default
nginx -t
systemctl enable nginx
systemctl restart nginx

if [[ -n "${DOMAIN}" && -n "${EMAIL}" ]]; then
  echo "==> Ativando HTTPS gratuito (Let's Encrypt) para ${DOMAIN}..."
  certbot --nginx --non-interactive --agree-tos -m "${EMAIL}" -d "${DOMAIN}" --redirect || \
    echo "AVISO: Certbot falhou. Verifique se o DNS de ${DOMAIN} ja aponta para ${EXTERNAL_IP}."
fi

echo ""
echo "======================================================================"
echo " DEPLOY CONCLUIDO COM SUCESSO!"
echo "======================================================================"
if [[ -n "${DOMAIN}" ]]; then
  echo " Site:  https://${DOMAIN}/ (ou http://${EXTERNAL_IP}/)"
  echo " Admin: https://${DOMAIN}/admin/"
else
  echo " Site:  http://${EXTERNAL_IP}/"
  echo " Admin: http://${EXTERNAL_IP}/admin/"
fi
echo ""
echo " Para criar seu usuario admin (se ainda nao criou):"
echo "   sudo -u www-data ${APP_DIR}/.venv/bin/python ${APP_DIR}/manage.py createsuperuser"
echo ""
echo " Para atualizar o site no futuro:"
echo "   sudo bash ${APP_DIR}/deploy/atualizar.sh"
echo "======================================================================"
