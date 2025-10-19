# Configuração do Gunicorn para produção no Render
import os

# Porta do servidor (Render define automaticamente)
bind = f"0.0.0.0:{os.environ.get('PORT', '10000')}"

# Número de workers (baseado no número de CPUs)
workers = int(os.environ.get('WEB_CONCURRENCY', 2))

# Timeout para requests
timeout = 120
keepalive = 2

# Logging
loglevel = 'info'
accesslog = '-'
errorlog = '-'

# Restart workers after processing this many requests
max_requests = 1000
max_requests_jitter = 100

# Worker class
worker_class = 'sync'

# Preload app for better performance
preload_app = True

# Worker connections
worker_connections = 1000

# Enable stdio inheritance
capture_output = True

# Security
forwarded_allow_ips = '*'
secure_scheme_headers = {
    'X-FORWARDED-PROTO': 'https',
}