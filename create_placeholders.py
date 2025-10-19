# Script para criar placeholders SVG
import os

def create_svg_placeholder(filename, width, height, text, color="#E0E0E0", text_color="#757575"):
    svg_content = f'''<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
    <rect width="100%" height="100%" fill="{color}"/>
    <text x="50%" y="50%" font-family="Arial, sans-serif" font-size="14" 
          fill="{text_color}" text-anchor="middle" dominant-baseline="middle">{text}</text>
</svg>'''
    
    # Criar diretório se não existir
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(svg_content)
    
    print(f"Placeholder criado: {filename}")

# Criar placeholders
base_path = "static/img"

# Placeholder para categoria
create_svg_placeholder(f"{base_path}/placeholder-category.jpg", 400, 300, "Categoria", "#F4E4BC", "#2C2C2C")

# Placeholder para produto  
create_svg_placeholder(f"{base_path}/placeholder-product.jpg", 300, 300, "Produto", "#F0E68C", "#2C2C2C")

# Produtos específicos
create_svg_placeholder(f"{base_path}/produtos/kit-carro-luxo.jpg", 300, 300, "Kit Carro Luxo", "#F4E4BC", "#2C2C2C")
create_svg_placeholder(f"{base_path}/produtos/kit-quarto-relax.jpg", 300, 300, "Kit Quarto Relax", "#F0E68C", "#2C2C2C")
create_svg_placeholder(f"{base_path}/produtos/difusor-premium.jpg", 300, 300, "Difusor Premium", "#D4AF37", "#2C2C2C")

# Logos
create_svg_placeholder(f"{base_path}/logo.svg", 220, 80, "AMAGO", "#D4AF37", "#2C2C2C")

# Favicon
create_svg_placeholder(f"{base_path}/favicon.ico", 32, 32, "A", "#D4AF37", "#2C2C2C")

print("Todos os placeholders foram criados!")