# Criando uma logo PNG simples que certamente vai funcionar
import os
from PIL import Image, ImageDraw, ImageFont

def create_simple_logo():
    # Criar uma imagem de 300x100 pixels
    img = Image.new('RGBA', (300, 100), (0, 0, 0, 0))  # Fundo transparente
    draw = ImageDraw.Draw(img)
    
    try:
        # Tentar usar fonte do sistema
        font_large = ImageFont.truetype("arial.ttf", 36)
        font_small = ImageFont.truetype("arial.ttf", 14)
    except:
        # Usar fonte padrão se não encontrar
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Desenhar "amago" em marrom
    draw.text((20, 25), "amago", fill=(139, 69, 19, 255), font=font_large)
    
    # Desenhar "cheiros com amor" em dourado
    draw.text((25, 65), "cheiros com amor", fill=(212, 175, 55, 255), font=font_small)
    
    # Desenhar folhas simples
    # Folha 1
    draw.ellipse([220, 15, 250, 45], fill=(212, 175, 55, 200))
    # Folha 2 
    draw.ellipse([240, 25, 270, 55], fill=(212, 175, 55, 150))
    # Folha 3
    draw.ellipse([260, 35, 290, 65], fill=(212, 175, 55, 100))
    
    # Salvar como PNG
    img.save("static/img/logo-amago.png", "PNG")
    print("Logo PNG criada: static/img/logo-amago.png")

try:
    create_simple_logo()
except Exception as e:
    print(f"Erro ao criar PNG: {e}")
    print("Criando logo SVG alternativa...")
    
    # SVG mais simples
    svg_simples = '''<svg width="300" height="100" xmlns="http://www.w3.org/2000/svg">
        <!-- Texto amago -->
        <text x="20" y="50" font-family="serif" font-size="36" font-weight="bold" 
              fill="#8B4513">amago</text>
        
        <!-- Texto cheiros com amor -->
        <text x="25" y="75" font-family="sans-serif" font-size="14" 
              fill="#D4AF37">cheiros com amor</text>
        
        <!-- Folhas simples -->
        <circle cx="235" cy="30" r="15" fill="#D4AF37" opacity="0.8"/>
        <circle cx="255" cy="40" r="15" fill="#D4AF37" opacity="0.6"/>
        <circle cx="275" cy="50" r="15" fill="#D4AF37" opacity="0.4"/>
    </svg>'''
    
    with open("static/img/logo-amago-simples.svg", 'w', encoding='utf-8') as f:
        f.write(svg_simples)
    
    print("Logo SVG simples criada: static/img/logo-amago-simples.svg")