# Criando logo melhor baseada na imagem original
import os

def create_amago_logo_melhorada():
    svg_content = '''<svg width="280" height="100" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="goldMain" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#D4AF37;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#B8941F;stop-opacity:1" />
        </linearGradient>
        <linearGradient id="brownMain" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#8B4513;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#654321;stop-opacity:1" />
        </linearGradient>
    </defs>
    
    <!-- Símbolo das folhas (inspirado na logo original) -->
    <g transform="translate(140, 20)">
        <!-- Folha principal curvada -->
        <path d="M0 0 Q15 -5 25 5 Q30 15 25 25 Q15 35 5 30 Q-5 20 0 10 Q5 5 0 0 Z" 
              fill="url(#goldMain)" stroke="#B8941F" stroke-width="0.5"/>
        
        <!-- Folha secundária -->
        <path d="M10 5 Q25 0 35 10 Q40 20 35 30 Q25 40 15 35 Q5 25 10 15 Q15 10 10 5 Z" 
              fill="url(#goldMain)" opacity="0.8" stroke="#B8941F" stroke-width="0.5"/>
        
        <!-- Folha terciária -->
        <path d="M20 10 Q35 5 45 15 Q50 25 45 35 Q35 45 25 40 Q15 30 20 20 Q25 15 20 10 Z" 
              fill="url(#goldMain)" opacity="0.6" stroke="#B8941F" stroke-width="0.5"/>
        
        <!-- Nervuras centrais -->
        <line x1="10" y1="5" x2="15" y2="30" stroke="#8B6914" stroke-width="1" opacity="0.7"/>
        <line x1="20" y1="10" x2="25" y2="35" stroke="#8B6914" stroke-width="1" opacity="0.7"/>
        <line x1="30" y1="15" x2="35" y2="40" stroke="#8B6914" stroke-width="1" opacity="0.7"/>
    </g>
    
    <!-- Texto "amago" - maior e mais visível -->
    <text x="20" y="75" font-family="serif" font-size="42" font-weight="bold" 
          fill="url(#brownMain)" letter-spacing="-2px">amago</text>
    
    <!-- Texto "cheiros com amor" - mais visível -->
    <text x="25" y="92" font-family="sans-serif" font-size="16" font-weight="500"
          fill="url(#goldMain)" letter-spacing="1px">cheiros com amor</text>
</svg>'''
    
    with open("static/img/logo-amago-oficial.svg", 'w', encoding='utf-8') as f:
        f.write(svg_content)
    
    print("Logo Amago melhorada criada!")

create_amago_logo_melhorada()