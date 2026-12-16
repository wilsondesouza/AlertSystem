"""
Configuração do AlertSystem
"""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

# O serviço do systemd não carrega variáveis do shell. Carregue o .env ao lado
# deste arquivo para que app.py e alert_monitor.py usem a mesma configuração.
load_dotenv(BASE_DIR / ".env")

# ========================================
# CONFIGURAÇÃO DO BANCO DE DADOS
# ========================================

# Opção 1: Usar banco de dados real do SmartLume (RECOMENDADO)
# Caminho usado no OrangePi. O nome da pasta é sensível a maiúsculas/minúsculas.
SMARTLUME_DB_PATH = Path("/opt/shared_databases/sistema.db")

# Opção 2: Usar banco de dados local (cópia antiga - NÃO RECOMENDADO)
LOCAL_DB_PATH = BASE_DIR / "db" / "sistema.db"

# Opção 3: Usar variável de ambiente (útil para produção)
ENV_DB_PATH = os.environ.get("SISTEMA_DB_PATH")
ENV_DB = Path(ENV_DB_PATH).expanduser() if ENV_DB_PATH else None

# ========================================
# ESCOLHA QUAL BANCO DE DADOS USAR
# ========================================

# Prioridade: Variável de ambiente > SmartLume > Local
if ENV_DB and ENV_DB.exists():
    DB_PATH = ENV_DB
    DB_SOURCE = "environment variable"
elif SMARTLUME_DB_PATH.exists():
    DB_PATH = SMARTLUME_DB_PATH
    DB_SOURCE = "SmartLume (real-time)"
else:
    DB_PATH = LOCAL_DB_PATH
    if ENV_DB:
        DB_SOURCE = (
            "local copy (WARNING: configured database was not found at "
            f"{ENV_DB})"
        )
    else:
        DB_SOURCE = "local copy (WARNING: may be outdated)"

# ========================================
# CONFIGURAÇÕES DE EMAIL
# ========================================

EMAILJS_SERVICE_ID = os.environ.get("EMAILJS_SERVICE_ID", "")
EMAILJS_TEMPLATE_ID = os.environ.get("EMAILJS_TEMPLATE_ID", "")
EMAILJS_PUBLIC_KEY = os.environ.get("EMAILJS_PUBLIC_KEY", "")
EMAILJS_PRIVATE_KEY = os.environ.get("EMAILJS_PRIVATE_KEY", "")
EMAILJS_API_URL = 'https://api.emailjs.com/api/v1.0/email/send'

# ========================================
# CONFIGURAÇÕES DE MONITORAMENTO
# ========================================

# Intervalo de verificação (em segundos)
CHECK_INTERVAL = 30

# Janela de tempo para buscar leituras recentes (em minutos)
READING_WINDOW_MINUTES = 10

# ========================================
# DEBUG
# ========================================

def print_config():
    """Imprime a configuração atual do AlertSystem"""
    print("=" * 60)
    print("ALERTSYSTEM - CONFIGURAÇÃO")
    print("=" * 60)
    print(f"Banco de dados: {DB_PATH}")
    print(f"Fonte: {DB_SOURCE}")
    print(f"Arquivo existe? {DB_PATH.exists()}")
    print("=" * 60)
    print(f"EmailJS Service ID: {EMAILJS_SERVICE_ID}")
    print("=" * 60)
    print(f"Intervalo de verificação: {CHECK_INTERVAL}s")
    print(f"Janela de leituras: {READING_WINDOW_MINUTES} minuto(s)")
    print("=" * 60)

if __name__ == '__main__':
    print_config()
