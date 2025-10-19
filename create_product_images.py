# Script para criar imagens realistas dos produtos
import os

def create_product_svg(filename, width, height, title, subtitle, price, bg_color="#F5F1EB", accent_color="#8B4513"):
    svg_content = f'''<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:{bg_color};stop-opacity:1" />
            <stop offset="100%" style="stop-color:#FFFFFF;stop-opacity:1" />
        </linearGradient>
    </defs>
    
    <!-- Background -->
    <rect width="100%" height="100%" fill="url(#bg)"/>
    
    <!-- Minimal Frame -->
    <rect x="10" y="10" width="{width-20}" height="{height-20}" fill="white" rx="8" stroke="#E0E0E0" stroke-width="1" opacity="0.8"/>
    
    <!-- Product Bottle Shape -->
    <rect x="{width//2-15}" y="80" width="30" height="80" fill="{accent_color}" rx="15" opacity="0.7"/>
    <rect x="{width//2-10}" y="70" width="20" height="15" fill="{accent_color}" rx="2" opacity="0.9"/>
    
    <!-- Minimalist Details -->
    <circle cx="{width//2}" cy="110" r="2" fill="white" opacity="0.8"/>
    <rect x="{width//2-8}" y="120" width="16" height="2" fill="white" rx="1" opacity="0.6"/>
    <rect x="{width//2-5}" y="135" width="10" height="1" fill="white" rx="0.5" opacity="0.6"/>
    
    <!-- Title -->
    <text x="{width//2}" y="200" font-family="Arial, sans-serif" font-size="14" font-weight="600"
          fill="#6B4E3D" text-anchor="middle">{title}</text>
    
    <!-- Subtitle -->
    <text x="{width//2}" y="220" font-family="Arial, sans-serif" font-size="11"
          fill="#A0522D" text-anchor="middle">{subtitle}</text>
    
    <!-- Price -->
    <text x="{width//2}" y="250" font-family="Arial, sans-serif" font-size="16" font-weight="bold"
          fill="{accent_color}" text-anchor="middle">R$ {price}</text>
    
    <!-- Natural Elements -->
    <circle cx="40" cy="40" r="2" fill="{accent_color}" opacity="0.3"/>
    <circle cx="{width-40}" cy="40" r="2" fill="{accent_color}" opacity="0.3"/>
    <circle cx="40" cy="{height-40}" r="2" fill="{accent_color}" opacity="0.3"/>
    <circle cx="{width-40}" cy="{height-40}" r="2" fill="{accent_color}" opacity="0.3"/>
</svg>'''
    
    # Criar diretório se não existir
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(svg_content)
    
    print(f"Imagem criada: {filename}")

# Criar imagens dos produtos
base_path = "static/img/produtos"

# Produtos com imagens no estilo Avatim
produtos = [
    {
        'file': 'difusor-silvestre-250ml.jpg',
        'title': 'Difusor Silvestre',
        'subtitle': '250ml',
        'price': '89,90',
        'bg': '#E8F5E8',
        'accent': '#228B22'
    },
    {
        'file': 'difusor-amane-250ml.jpg',
        'title': 'Difusor Amane',
        'subtitle': '250ml',
        'price': '89,90',
        'bg': '#F5F1EB',
        'accent': '#8B4513'
    },
    {
        'file': 'kit-difusor-fascinio.jpg',
        'title': 'Kit Fascínio',
        'subtitle': 'Coleção Completa',
        'price': '129,90',
        'bg': '#FFF8DC',
        'accent': '#D2691E'
    },
    {
        'file': 'difusor-terra-madre.jpg',
        'title': 'Terra Madre',
        'subtitle': '350ml',
        'price': '119,90',
        'bg': '#F4E4BC',
        'accent': '#A0522D'
    },
    {
        'file': 'difusor-vanilla-noir.jpg',
        'title': 'Vanilla Noir',
        'subtitle': '100ml',
        'price': '65,90',
        'bg': '#F5F5DC',
        'accent': '#8B4513'
    },
    {
        'file': 'essencia-refil-210ml.jpg',
        'title': 'Essência Refil',
        'subtitle': '210ml',
        'price': '45,90',
        'bg': '#E6E6FA',
        'accent': '#483D8B'
    }
]

for produto in produtos:
    create_product_svg(
        f"{base_path}/{produto['file']}", 
        300, 300, 
        produto['title'], 
        produto['subtitle'], 
        produto['price'],
        produto['bg'],
        produto['accent']
    )

print("Todas as imagens dos produtos foram criadas!")