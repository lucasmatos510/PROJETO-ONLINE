# 🌸 Amago - Cheiros com Amor

Uma plataforma de e-commerce moderna e elegante para perfumaria e difusores, desenvolvida com Flask e focada em proporcionar uma experiência única de compra online.

## ✨ Características Principais

- **🛍️ E-commerce Completo**: Sistema de carrinho, checkout e gestão de pedidos
- **👤 Sistema de Usuários**: Registro, login e perfis personalizados  
- **🎨 Design Responsivo**: Interface elegante que funciona perfeitamente em mobile e desktop
- **🔍 Busca Inteligente**: Sistema de pesquisa por produtos e categorias
- **📱 Mobile-First**: Otimizado para dispositivos móveis com swipe e touch
- **🎯 Linha ÂMAGO**: Showcase especial de produtos premium
- **💳 Múltiplos Pagamentos**: PIX, cartão de crédito e outras opções

## �️ Tecnologias Utilizadas

### Backend
- **Python 3.13+**
- **Flask 2.3.3** - Framework web
- **SQLite3** - Banco de dados
- **Werkzeug** - Utilitários WSGI

### Frontend
- **HTML5** & **CSS3**
- **JavaScript ES6+**
- **Font Awesome** - Ícones
- **Google Fonts** - Tipografia (Playfair Display, Inter)

### Design System
- **CSS Custom Properties** - Variáveis CSS
- **Flexbox & Grid** - Layout responsivo
- **Mobile-First** - Approach responsivo
- **Smooth Animations** - Transições suaves

## 🚀 Instalação e Configuração

### Pré-requisitos
- Python 3.9 ou superior
- pip (gerenciador de pacotes Python)

### 1. Clone o repositório
```bash
git clone https://github.com/[seu-usuario]/amago-perfumaria.git
cd amago-perfumaria
```

### 2. Crie um ambiente virtual
```bash
python -m venv .venv
```

### 3. Ative o ambiente virtual
**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
source .venv/bin/activate
```

### 4. Instale as dependências
```bash
pip install -r requirements.txt
```

### 5. Inicialize o banco de dados
```bash
python app.py
```

### 6. Acesse a aplicação
Abra seu navegador e vá para: `http://localhost:5000`

## 📁 Estrutura do Projeto

```
amago-perfumaria/
├── app.py                 # Aplicação principal Flask
├── requirements.txt       # Dependências Python
├── README.md             # Documentação
├── .gitignore           # Arquivos ignorados pelo Git
├── static/              # Arquivos estáticos
│   ├── css/
│   │   └── style.css    # Estilos principais
│   ├── js/
│   │   └── main.js      # JavaScript principal
│   ├── img/             # Imagens
│   │   ├── produtos/    # Fotos dos produtos
│   │   └── *.png        # Logos e imagens do site
│   └── videos/          # Vídeos da loja física
├── templates/           # Templates HTML
│   ├── base.html        # Template base
│   ├── index.html       # Página inicial
│   ├── catalogo.html    # Catálogo de produtos
│   ├── sobre.html       # Página "Quem Somos"
│   ├── login.html       # Login de usuários
│   └── registro.html    # Registro de usuários
└── create_*.py          # Scripts de criação de logos/imagens
```

## 🎨 Design e UX

### Paleta de Cores
- **Primária**: `#8B4513` (Marrom elegante)
- **Secundária**: `#D4AF37` (Dourado sofisticado)
- **Accent**: `#F9F6F0` (Creme suave)

### Tipografia
- **Headings**: Playfair Display (Serif elegante)
- **Body**: Inter (Sans-serif moderna)

### Funcionalidades UX
- **Swipe Navigation**: Navegação por toque no mobile
- **Smooth Scrolling**: Rolagem suave
- **Hover Effects**: Animações interativas
- **Loading States**: Estados de carregamento
- **Responsive Images**: Imagens otimizadas

## 🔧 Funcionalidades Principais

### 🛍️ E-commerce
- Catálogo de produtos com categorias
- Sistema de carrinho de compras
- Checkout simplificado
- Gestão de pedidos

### 👥 Usuários
- Registro e autenticação
- Perfis personalizados
- Histórico de compras
- Sistema de sessões

### � Busca e Navegação
- Busca inteligente por nome e descrição
- Filtros por categoria
- Sugestões de pesquisa
- Navegação intuitiva

### 📱 Mobile Features
- Layout responsivo
- Touch gestures (swipe)
- Menu mobile otimizado
- Performance otimizada

## � Deploy e Produção

### Variáveis de Ambiente Recomendadas
```bash
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=sua_chave_secreta_aqui
```

### Plataformas Recomendadas
- **Heroku** - Deploy simples
- **Vercel** - Para projetos Flask
- **PythonAnywhere** - Hospedagem Python
- **DigitalOcean** - VPS completo

## 🤝 Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

**Lucas** - Desenvolvedor Full Stack
- Especialista em Flask e Python
- Design System e UX/UI
- E-commerce e sistemas web

## 🙏 Agradecimentos

- Font Awesome pelos ícones
- Google Fonts pelas tipografias
- Comunidade Flask pela documentação
- Inspiração design: Avatim e sites premium

---

**🌸 Amago - Cheiros com Amor** | *Desperte seus sentidos com fragrâncias que tocam o coração*