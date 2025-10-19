#!/usr/bin/env python3
"""
Script de inicialização para deploy no Render
"""

import os
import sys
import logging

# Configurar logging básico
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Função principal de inicialização"""
    try:
        logger.info("� Iniciando ÂMAGO Aromas...")
        
        # Informações do ambiente
        logger.info(f"Python: {sys.version}")
        logger.info(f"Diretório: {os.getcwd()}")
        logger.info(f"Porta: {os.environ.get('PORT', '5000')}")
        
        # Verificar se os arquivos essenciais existem
        required_files = ['app.py', 'templates', 'static']
        for file in required_files:
            if os.path.exists(file):
                logger.info(f"✅ {file} encontrado")
            else:
                logger.error(f"❌ {file} não encontrado")
        
        # Importar a aplicação
        logger.info("📦 Importando aplicação...")
        from app import app, init_db
        
        # Inicializar banco de dados
        logger.info("�️ Configurando banco de dados...")
        init_db()
        
        # Configurar servidor
        port = int(os.environ.get('PORT', 5000))
        logger.info(f"🌐 Servidor configurado na porta {port}")
        
        # Iniciar aplicação
        app.run(
            host='0.0.0.0',
            port=port,
            debug=False,
            threaded=True
        )
        
    except ImportError as e:
        logger.error(f"❌ Erro de importação: {e}")
        logger.error("Arquivos Python disponíveis:")
        for file in os.listdir('.'):
            if file.endswith('.py'):
                logger.error(f"  - {file}")
        sys.exit(1)
        
    except Exception as e:
        logger.error(f"❌ Erro crítico: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()