#!/usr/bin/env python3
"""
Script de inicialização otimizado para Render
ÂMAGO Aromas - Deploy em Produção
"""

import os
import sys
import logging
from pathlib import Path

# Configurar logging robusto para produção
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)

logger = logging.getLogger(__name__)

def check_environment():
    """Verifica o ambiente e dependências"""
    logger.info("🔍 Verificando ambiente de produção...")
    
    # Verificar versão do Python
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    logger.info(f"Python: {python_version}")
    
    # Verificar diretório atual
    current_dir = Path.cwd()
    logger.info(f"Diretório: {current_dir}")
    
    # Verificar arquivos essenciais
    required_files = ['app.py', 'templates', 'static', 'requirements.txt']
    missing_files = []
    
    for file_path in required_files:
        if Path(file_path).exists():
            logger.info(f"✅ {file_path}")
        else:
            missing_files.append(file_path)
            logger.error(f"❌ {file_path} não encontrado")
    
    if missing_files:
        logger.error(f"Arquivos ausentes: {missing_files}")
        return False
    
    # Verificar variáveis de ambiente de forma segura
    port_raw = os.environ.get('PORT', '10000')
    port_clean = ''.join(filter(str.isdigit, str(port_raw)))
    port_display = port_clean if port_clean else '10000'
    
    secret_key = os.environ.get('SECRET_KEY', 'default')
    flask_env = os.environ.get('FLASK_ENV', 'production')
    
    logger.info(f"Porta detectada: {port_display}")
    logger.info(f"Environment: {flask_env}")
    logger.info(f"Secret Key: {'✅ Configurado' if secret_key != 'default' else '⚠️  Usando padrão'}")
    
    return True

def main():
    """Função principal de inicialização"""
    try:
        logger.info("🚀 Iniciando ÂMAGO Aromas - Deploy Render")
        
        # Verificar ambiente
        if not check_environment():
            logger.error("❌ Falha na verificação do ambiente")
            sys.exit(1)
        
        # Importar Flask app
        logger.info("📦 Importando aplicação Flask...")
        try:
            from app import app, init_db
            logger.info("✅ Aplicação importada com sucesso")
        except ImportError as e:
            logger.error(f"❌ Erro ao importar app: {e}")
            # Listar arquivos Python disponíveis
            py_files = list(Path('.').glob('*.py'))
            logger.error(f"Arquivos Python encontrados: {[f.name for f in py_files]}")
            raise
        
        # Inicializar banco de dados
        logger.info("🗄️ Inicializando banco de dados...")
        try:
            init_db()
            logger.info("✅ Banco de dados inicializado")
        except Exception as e:
            logger.error(f"❌ Erro no banco: {e}")
            # Continuar mesmo com erro no banco para debug
            logger.warning("⚠️  Continuando sem inicialização do banco")
        
        # Configurar servidor com tratamento robusto de porta
        def get_port():
            """Obtém a porta de forma segura"""
            try:
                port_env = os.environ.get('PORT', '10000')
                # Remove espaços e caracteres extras
                port_clean = ''.join(filter(str.isdigit, str(port_env)))
                if port_clean:
                    return int(port_clean)
                else:
                    logger.warning("⚠️  PORT inválida, usando padrão 10000")
                    return 10000
            except (ValueError, TypeError) as e:
                logger.warning(f"⚠️  Erro ao processar PORT: {e}, usando padrão 10000")
                return 10000
        
        port = get_port()
        host = '0.0.0.0'
        debug = os.environ.get('FLASK_ENV') != 'production'
        
        logger.info(f"🌐 Configurando servidor:")
        logger.info(f"  - Host: {host}")
        logger.info(f"  - Port: {port}")
        logger.info(f"  - Debug: {debug}")
        
        # Configurações de produção
        if not debug:
            app.config['DEBUG'] = False
            app.config['TESTING'] = False
            app.config['ENV'] = 'production'
            logger.info("🔒 Modo produção ativado")
        
        # Iniciar servidor
        logger.info("🎯 Iniciando servidor Flask...")
        app.run(
            host=host,
            port=port,
            debug=debug,
            threaded=True,
            use_reloader=False  # Importante para produção
        )
        
    except KeyboardInterrupt:
        logger.info("⏹️  Servidor interrompido pelo usuário")
        sys.exit(0)
        
    except Exception as e:
        logger.error(f"❌ Erro crítico: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()