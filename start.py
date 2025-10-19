#!/usr/bin/env python3
"""
Script de inicialização para deploy no Render
"""

import os
import sys
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Adicionar o diretório do projeto ao Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    logger.info("🔧 Importando módulos...")
    from app import app, init_db
    
    # Inicializar banco de dados
    logger.info("🔧 Inicializando banco de dados...")
    init_db()
    logger.info("✅ Banco de dados inicializado!")
    
    if __name__ == "__main__":
        # Configurações para produção
        port = int(os.environ.get('PORT', 5000))
        debug = os.environ.get('FLASK_ENV') != 'production'
        
        logger.info(f"🚀 Iniciando Amago - Cheiros com Amor")
        logger.info(f"🌐 Porta: {port}")
        logger.info(f"🔧 Debug: {debug}")
        logger.info(f"🔧 Environment: {os.environ.get('FLASK_ENV', 'development')}")
        
        # Configurações do Flask para produção
        app.config['DEBUG'] = debug
        app.config['ENV'] = 'production' if not debug else 'development'
        
        app.run(
            host='0.0.0.0',
            port=port,
            debug=debug,
            threaded=True
        )
        
except ImportError as e:
    logger.error(f"❌ Erro de importação: {e}")
    sys.exit(1)
except Exception as e:
    logger.error(f"❌ Erro ao inicializar aplicação: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)