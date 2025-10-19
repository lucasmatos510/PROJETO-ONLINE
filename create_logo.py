# Script para criar logo da ESSENTIA
import os

def create_logo_svg():
    svg_content = '''<svg width="200" height="60" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="logoGradient" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#E8B4A0;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#D4968A;stop-opacity:1" />
        </linearGradient>
        <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
            <feDropShadow dx="1" dy="1" stdDeviation="1" flood-color="#B08D66" flood-opacity="0.3"/>
        </filter>
    </defs>
    
    <!-- Background Heart -->
    <path d="M30 20 C25 15, 15 15, 15 25 C15 35, 30 45, 30 45 C30 45, 45 35, 45 25 C45 15, 35 15, 30 20 Z" 
          fill="url(#logoGradient)" filter="url(#shadow)"/>
    
    <!-- Inner Heart Detail -->
    <circle cx="25" cy="25" r="3" fill="#F5D5C8" opacity="0.8"/>
    <circle cx="35" cy="25" r="3" fill="#F5D5C8" opacity="0.8"/>
    
    <!-- Brand Name -->
    <text x="70" y="25" font-family="serif" font-size="18" font-weight="bold" fill="#D4968A">Amago</text>
    <text x="70" y="42" font-family="sans-serif" font-size="10" fill="#B08D66" opacity="0.9">AROMAS DE AMOR</text>
</svg>'''
    
    # Criar diretório se não existir
    os.makedirs("static/img", exist_ok=True)
    
    with open("static/img/logo-amago.svg", 'w', encoding='utf-8') as f:
        f.write(svg_content)
    
    print("Logo Amago criado: static/img/logo-amago.svg")

def create_favicon():
    favicon_content = '''<svg width="32" height="32" xmlns="http://www.w3.org/2000/svg">
    <path d="M16 6 C12 3, 5 3, 5 10 C5 18, 16 26, 16 26 C16 26, 27 18, 27 10 C27 3, 20 3, 16 6 Z" 
          fill="#E8B4A0"/>
    <circle cx="12" cy="12" r="2" fill="#F5D5C8"/>
    <circle cx="20" cy="12" r="2" fill="#F5D5C8"/>
</svg>'''
    
    with open("static/img/favicon.svg", 'w', encoding='utf-8') as f:
        f.write(favicon_content)
    
    print("Favicon criado: static/img/favicon.svg")

# Executar criação
create_logo_svg()
create_favicon()
print("Logos criados com sucesso!")