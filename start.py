#!/usr/bin/env python3
"""
Script de inicialização para deploy no Render
"""

import os
import sys

# Adicionar o diretório do projeto ao Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import app, init_db
    
    # Inicializar banco de dados
    print("🔧 Inicializando banco de dados...")
    init_db()
    print("✅ Banco de dados inicializado!")
    
    if __name__ == "__main__":
        # Configurações para produção
        port = int(os.environ.get('PORT', 5000))
        debug = os.environ.get('FLASK_ENV') != 'production'
        
        print(f"🚀 Iniciando Amago - Cheiros com Amor")
        print(f"🌐 Porta: {port}")
        print(f"🔧 Debug: {debug}")
        
        app.run(
            host='0.0.0.0',
            port=port,
            debug=debug
        )
        
except Exception as e:
    print(f"❌ Erro ao inicializar aplicação: {e}")
    sys.exit(1)