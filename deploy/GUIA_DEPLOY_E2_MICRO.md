# Guia de Deploy Automatizado — Google Cloud `e2-micro` (Free Tier 30 GB)

Este guia sobe o **Andrômeda Studio 3D** em uma VM gratuita do Google Cloud Compute Engine (`e2-micro`, 1 GB RAM, 30 GB de disco) com **1 comando**.

---

## 1. Subir suas alterações para o GitHub (no seu PC)

No terminal do seu projeto (`PROJETO_LOJA_IMPRESSAO`), envie os arquivos novos para o repositório:

```powershell
git add .
git commit -m "Configura deploy automatizado para GCP e2-micro"
git push origin main
```

---

## 2. Criar a VM `e2-micro` 100% Gratuita no Google Cloud

No [Google Cloud Console → Compute Engine → Instâncias de VM](https://console.cloud.google.com/compute/instances), clique em **Criar instância** e use exatamente estas opções para ficar no **Always Free Tier**:

| Opção | Valor para manter 100% gratuito |
| :--- | :--- |
| **Região** | `us-west1` (Oregon), `us-central1` (Iowa) **ou** `us-east1` (Carolina do Sul) |
| **Tipo de máquina** | Série **E2** → **`e2-micro`** (2 vCPU compartilhadas, 1 GB de memória) |
| **Disco de inicialização** | **Ubuntu 24.04 LTS** (ou 22.04 LTS) |
| **Tipo de disco** | **Disco permanente padrão** (*Standard persistent disk*) — **não** use Balanced/SSD |
| **Tamanho do disco** | **30 GB** |
| **Firewall** | Marque **Permitir tráfego HTTP** e **Permitir tráfego HTTPS** |

Clique em **Criar**. Quando a VM ficar verde, clique no botão **SSH** ao lado dela.

---

## 3. Rodar o Deploy 100% Automatizado (1 comando no SSH da VM)

### Opção A — Acessar direto pelo IP externo da VM (HTTP)

Cole no terminal SSH da VM:

```bash
curl -fsSL https://raw.githubusercontent.com/gnecco-bot/PROJETO_LOJA_IMPRESSAO/main/deploy/deploy_e2_micro.sh | sudo bash
```

### Opção B — Com domínio próprio + HTTPS gratuito (Let's Encrypt)

Antes, aponte o registro DNS **A** do seu domínio para o **IP externo** da VM. Depois rode:

```bash
curl -fsSL https://raw.githubusercontent.com/gnecco-bot/PROJETO_LOJA_IMPRESSAO/main/deploy/deploy_e2_micro.sh | sudo DOMAIN="seusite.com.br" EMAIL="seuemail@gmail.com" bash
```

> **O que o script faz sozinho:**
> 1. Cria **2 GB de Swap** (evita falta de memória nos 1 GB de RAM da `e2-micro`).
> 2. Instala Python 3, venv, Git, Nginx e Certbot.
> 3. Clona o repositório em `/var/www/andromeda-studio` e instala `requirements.txt`.
> 4. Detecta automaticamente o IP externo da VM e gera `.env` com `DJANGO_SECRET_KEY` aleatória e `DJANGO_DEBUG=False`.
> 5. Executa `migrate`, `popular_loja` (cadastra os 52 produtos e categorias) e `collectstatic`.
> 6. Configura o **Gunicorn** via `systemd` (2 workers / 2 threads, otimizado para `e2-micro`).
> 7. Configura o **Nginx** servindo `/static/` e `/media/` direto com Gzip e proxy reverso.
> 8. Ativa HTTPS automático se `DOMAIN` e `EMAIL` forem informados.

---

## 4. Criar seu usuário Administrador (`/admin/`)

No terminal SSH da VM:

```bash
sudo -u www-data /var/www/andromeda-studio/.venv/bin/python /var/www/andromeda-studio/manage.py createsuperuser
```

---

## 5. Como atualizar o site no futuro

Sempre que você fizer um `git push` no seu PC, basta rodar na VM:

```bash
sudo bash /var/www/andromeda-studio/deploy/atualizar.sh
```

## Comandos úteis de diagnóstico na VM

```bash
# Ver logs em tempo real do Django/Gunicorn
sudo journalctl -u andromeda -f

# Ver status dos serviços
sudo systemctl status andromeda nginx
```
