# Script para recriar a logo oficial da Amago
import os

def create_amago_official_logo():
    svg_content = '''<svg width="240" height="120" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="goldGradient" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#D4AF37;stop-opacity:1" />
            <stop offset="50%" style="stop-color:#B8941F;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#8B6914;stop-opacity:1" />
        </linearGradient>
        <linearGradient id="brownGradient" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#8B4513;stop-opacity:1" />
            <stop offset="50%" style="stop-color:#A0522D;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#654321;stop-opacity:1" />
        </linearGradient>
    </defs>
    
    <!-- Folhas estilizadas -->
    <!-- Folha principal (grande) -->
    <path d="M120 10 Q140 15 145 35 Q140 50 125 55 Q110 50 105 35 Q110 15 120 10 Z" 
          fill="url(#goldGradient)" opacity="0.9"/>
    
    <!-- Folha secundária -->
    <path d="M135 20 Q150 25 155 40 Q150 52 140 57 Q130 52 125 40 Q130 25 135 20 Z" 
          fill="url(#goldGradient)" opacity="0.7"/>
    
    <!-- Folha terciária -->
    <path d="M145 30 Q160 35 165 45 Q160 55 150 60 Q140 55 135 45 Q140 35 145 30 Z" 
          fill="url(#goldGradient)" opacity="0.5"/>
    
    <!-- Linhas das nervuras -->
    <line x1="120" y1="15" x2="125" y2="50" stroke="#B8941F" stroke-width="1" opacity="0.6"/>
    <line x1="135" y1="25" x2="140" y2="52" stroke="#B8941F" stroke-width="1" opacity="0.6"/>
    <line x1="145" y1="35" x2="150" y2="55" stroke="#B8941F" stroke-width="1" opacity="0.6"/>
    
    <!-- Texto "amago" -->
    <text x="30" y="85" font-family="serif" font-size="36" font-weight="bold" fill="url(#brownGradient)" letter-spacing="-1px">amago</text>
    
    <!-- Texto "cheiros com amor" -->
    <text x="55" y="105" font-family="sans-serif" font-size="14" fill="url(#goldGradient)" letter-spacing="2px" opacity="0.8">cheiros com amor</text>
</svg>'''
    
    # Criar diretório se não existir
    os.makedirs("static/img", exist_ok=True)
    
    with open("static/img/logo-amago-oficial.svg", 'w', encoding='utf-8') as f:
        f.write(svg_content)
    
    print("Logo oficial Amago criada: static/img/logo-amago-oficial.svg")

def create_amago_favicon():
    favicon_content = '''<svg width="32" height="32" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#D4AF37;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#B8941F;stop-opacity:1" />
        </linearGradient>
    </defs>
    
    <!-- Folhas minimalistas -->
    <path d="M16 4 Q22 6 24 12 Q22 18 18 20 Q14 18 12 12 Q14 6 16 4 Z" 
          fill="url(#goldGrad)"/>
    <path d="M20 8 Q26 10 28 14 Q26 20 22 22 Q18 20 16 14 Q18 10 20 8 Z" 
          fill="url(#goldGrad)" opacity="0.7"/>
    
    <!-- Letra A minimalista -->
    <text x="16" y="28" font-family="serif" font-size="12" font-weight="bold" 
          fill="#8B4513" text-anchor="middle">A</text>
</svg>'''
    
    with open("static/img/favicon.svg", 'w', encoding='utf-8') as f:
        f.write(favicon_content)
    
    print("Favicon oficial criado: static/img/favicon.svg")

# Executar
create_amago_official_logo()
create_amago_favicon()
print("Logo oficial implementada com sucesso!")