"""
💕 Amago com Cheiro de Amor - Perfumaria Especial
E-commerce romântico de aromas, difusores e kits especiais

Desenvolvido com Flask + SQLite + Design Moderno
Criando momentos especiais através dos aromas
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import os
import hashlib
from datetime import datetime, timedelta
import uuid

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'amago_secret_key_2025')

# Configuração do banco de dados
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'amago.db')

# Handler de erros
@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', erro="Página não encontrada", codigo=404), 404

@app.errorhandler(500)
def internal_error(e):
    return render_template('error.html', erro="Erro interno do servidor", codigo=500), 500

def get_db_connection():
    """Conecta ao banco de dados SQLite"""
    try:
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception as e:
        print(f"Erro ao conectar com banco: {e}")
        raise

def init_db():
    """Inicializa o banco de dados com todas as tabelas"""
    try:
        print("Criando banco de dados...")
        
        # Certificar que o diretório existe
        db_dir = os.path.dirname(DATABASE)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
        
        conn = get_db_connection()
        
        # Tabela de usuários
        conn.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                senha TEXT NOT NULL,
                telefone TEXT,
                endereco TEXT,
                cidade TEXT,
                cep TEXT,
                is_admin BOOLEAN DEFAULT 0,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabela de categorias
        conn.execute('''
            CREATE TABLE IF NOT EXISTS categorias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                icone TEXT,
                ativa BOOLEAN DEFAULT 1
            )
        ''')
        
        # Tabela de produtos
        conn.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                preco REAL NOT NULL,
                categoria_id INTEGER,
                imagem TEXT,
                estoque INTEGER DEFAULT 0,
                ativo BOOLEAN DEFAULT 1,
                destaque BOOLEAN DEFAULT 0,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (categoria_id) REFERENCES categorias (id)
            )
        ''')
        
        # Tabela de carrinho
        conn.execute('''
            CREATE TABLE IF NOT EXISTS carrinho (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER,
                produto_id INTEGER,
                quantidade INTEGER DEFAULT 1,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id),
                FOREIGN KEY (produto_id) REFERENCES produtos (id)
            )
        ''')
        
        # Tabela de pedidos
        conn.execute('''
            CREATE TABLE IF NOT EXISTS pedidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER,
                total REAL NOT NULL,
                status TEXT DEFAULT 'pendente',
                forma_pagamento TEXT,
                endereco_entrega TEXT,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
            )
        ''')
        
        # Tabela de itens do pedido
        conn.execute('''
            CREATE TABLE IF NOT EXISTS itens_pedido (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pedido_id INTEGER,
                produto_id INTEGER,
                quantidade INTEGER,
                preco_unitario REAL,
                FOREIGN KEY (pedido_id) REFERENCES pedidos (id),
                FOREIGN KEY (produto_id) REFERENCES produtos (id)
            )
        ''')
        
        # Inserir dados básicos apenas se as tabelas estão vazias
        categorias_count = conn.execute('SELECT COUNT(*) FROM categorias').fetchone()[0]
        
        if categorias_count == 0:
            # Inserir categorias padrão
            categorias_padrao = [
                ('Kits para Carros', 'Aromas especiais para deixar seu carro sempre perfumado', 'fas fa-car'),
                ('Kits para Quartos', 'Fragrâncias relaxantes para seu ambiente íntimo', 'fas fa-bed'),
                ('Difusores', 'Difusores elétricos e por varetas para todos os ambientes', 'fas fa-wind'),
                ('Aromas Corporativos', 'Soluções profissionais para empresas e escritórios', 'fas fa-building'),
                ('Velas Aromáticas', 'Velas especiais com fragrâncias exclusivas', 'fas fa-fire'),
                ('Óleos Essenciais', 'Óleos puros para aromaterapia e bem-estar', 'fas fa-tint')
            ]
            
            for nome, desc, icone in categorias_padrao:
                conn.execute('''
                    INSERT OR IGNORE INTO categorias (nome, descricao, icone)
                    VALUES (?, ?, ?)
                ''', (nome, desc, icone))
            
            # Inserir produtos de exemplo
            produtos_exemplo = [
                ('Difusor de Essências Silvestre 250ml', 'Fragrância natural e relaxante com notas de eucalipto', 89.90, 3, 'difusor-silvestre-250ml.jpg', 25, 1, 1),
                ('Difusor de Essências Amane 250ml', 'Aroma sofisticado com toques florais e amadeirados', 89.90, 3, 'difusor-amane-250ml.jpg', 30, 1, 1),
                ('Kit Difusor Coleção Fascínio', 'Kit completo com difusor e essência exclusiva', 129.90, 1, 'kit-difusor-fascinio.jpg', 15, 1, 1),
                ('Difusor de Essências Terra Madre 350ml', 'Fragrância envolvente com notas terrosas', 119.90, 3, 'difusor-terra-madre.jpg', 20, 1, 1),
                ('Difusor de Essências Vanilla Noir 100ml', 'Baunilha sofisticada com notas amadeiradas', 65.90, 3, 'difusor-vanilla-noir.jpg', 18, 1, 1),
                ('Essência para Difusor Refil 210ml', 'Refil de essência concentrada - várias fragrâncias', 45.90, 6, 'essencia-refil-210ml.jpg', 35, 1, 1)
            ]
            
            for nome, desc, preco, cat_id, img, estoque, ativo, destaque in produtos_exemplo:
                conn.execute('''
                    INSERT OR IGNORE INTO produtos (nome, descricao, preco, categoria_id, imagem, estoque, ativo, destaque)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (nome, desc, preco, cat_id, img, estoque, ativo, destaque))
        
        conn.commit()
        conn.close()
        print("✅ Banco de dados inicializado com sucesso!")
        
    except Exception as e:
        print(f"❌ Erro ao inicializar banco: {e}")
        raise

@app.context_processor
def inject_globals():
    """Injeta variáveis globais nos templates"""
    return {
        'session': session,
        'carrinho_count': get_carrinho_count(),
        'is_admin': is_admin
    }

def hash_password(password):
    """Cria hash da senha"""
    return hashlib.sha256(password.encode()).hexdigest()

def get_carrinho_count():
    """Retorna quantidade de itens no carrinho"""
    if 'usuario_id' not in session:
        return 0
    
    conn = get_db_connection()
    count = conn.execute('''
        SELECT SUM(quantidade) FROM carrinho WHERE usuario_id = ?
    ''', (session['usuario_id'],)).fetchone()[0]
    conn.close()
    
    return count or 0

def is_admin():
    """Verifica se o usuário logado é administrador"""
    if 'usuario_id' not in session:
        return False
    
    conn = get_db_connection()
    usuario = conn.execute('''
        SELECT is_admin FROM usuarios WHERE id = ?
    ''', (session['usuario_id'],)).fetchone()
    conn.close()
    
    return usuario and usuario['is_admin']

def admin_required(f):
    """Decorator para rotas que requerem acesso de administrador"""
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not is_admin():
            flash('Acesso negado! Você precisa ser administrador.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ROTAS PRINCIPAIS
@app.route('/')
def index():
    """Página inicial com produtos em destaque"""
    try:
        conn = get_db_connection()
        
        # Produtos em destaque
        produtos_destaque = conn.execute('''
            SELECT p.*, c.nome as categoria_nome
            FROM produtos p
            JOIN categorias c ON p.categoria_id = c.id
            WHERE p.destaque = 1 AND p.ativo = 1
            ORDER BY p.criado_em DESC
            LIMIT 6
        ''').fetchall()
        
        # Categorias principais
        categorias = conn.execute('''
            SELECT * FROM categorias WHERE ativa = 1 ORDER BY nome
        ''').fetchall()
        
        conn.close()
        
        return render_template('index.html', 
                             produtos=produtos_destaque, 
                             categorias=categorias)
                             
    except Exception as e:
        print(f"❌ Erro na rota index: {e}")
        import traceback
        traceback.print_exc()
        
        # Tentar retornar página básica sem dados do banco
        try:
            return render_template('index.html', produtos=[], categorias=[])
        except Exception as e2:
            print(f"❌ Erro crítico no template: {e2}")
            return f"<h1>ÂMAGO Aromas</h1><p>Site em manutenção. Erro: {str(e)}</p>"

@app.route('/catalogo')
@app.route('/catalogo/<int:categoria_id>')
def catalogo(categoria_id=None):
    """Página do catálogo de produtos"""
    conn = get_db_connection()
    
    # Parâmetro de busca
    search = request.args.get('search', '').strip()
    
    if categoria_id:
        if search:
            produtos = conn.execute('''
                SELECT p.*, c.nome as categoria_nome
                FROM produtos p
                JOIN categorias c ON p.categoria_id = c.id
                WHERE p.categoria_id = ? AND p.ativo = 1 
                AND (LOWER(p.nome) LIKE LOWER(?) OR LOWER(p.descricao) LIKE LOWER(?))
                ORDER BY p.nome
            ''', (categoria_id, f'%{search}%', f'%{search}%')).fetchall()
        else:
            produtos = conn.execute('''
                SELECT p.*, c.nome as categoria_nome
                FROM produtos p
                JOIN categorias c ON p.categoria_id = c.id
                WHERE p.categoria_id = ? AND p.ativo = 1
                ORDER BY p.nome
            ''', (categoria_id,)).fetchall()
        
        categoria_atual = conn.execute('''
            SELECT * FROM categorias WHERE id = ?
        ''', (categoria_id,)).fetchone()
    else:
        if search:
            produtos = conn.execute('''
                SELECT p.*, c.nome as categoria_nome
                FROM produtos p
                JOIN categorias c ON p.categoria_id = c.id
                WHERE p.ativo = 1 
                AND (LOWER(p.nome) LIKE LOWER(?) OR LOWER(p.descricao) LIKE LOWER(?))
                ORDER BY p.nome
            ''', (f'%{search}%', f'%{search}%')).fetchall()
        else:
            produtos = conn.execute('''
                SELECT p.*, c.nome as categoria_nome
                FROM produtos p
                JOIN categorias c ON p.categoria_id = c.id
                WHERE p.ativo = 1
                ORDER BY p.nome
            ''').fetchall()
        categoria_atual = None
    
    categorias = conn.execute('''
        SELECT * FROM categorias WHERE ativa = 1 ORDER BY nome
    ''').fetchall()
    
    conn.close()
    
    return render_template('catalogo.html', 
                         produtos=produtos, 
                         categorias=categorias,
                         categoria_atual=categoria_atual,
                         search=search)

@app.route('/produto/<int:produto_id>')
def produto_detalhes(produto_id):
    """Página de detalhes do produto"""
    conn = get_db_connection()
    
    produto = conn.execute('''
        SELECT p.*, c.nome as categoria_nome
        FROM produtos p
        JOIN categorias c ON p.categoria_id = c.id
        WHERE p.id = ? AND p.ativo = 1
    ''', (produto_id,)).fetchone()
    
    if not produto:
        flash('Produto não encontrado!', 'error')
        return redirect(url_for('catalogo'))
    
    # Produtos relacionados da mesma categoria
    relacionados = conn.execute('''
        SELECT p.*, c.nome as categoria_nome
        FROM produtos p
        JOIN categorias c ON p.categoria_id = c.id
        WHERE p.categoria_id = ? AND p.id != ? AND p.ativo = 1
        ORDER BY RANDOM()
        LIMIT 4
    ''', (produto['categoria_id'], produto_id)).fetchall()
    
    conn.close()
    
    return render_template('produto.html', 
                         produto=produto, 
                         relacionados=relacionados)

# ROTAS DE AUTENTICAÇÃO
@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login de usuário"""
    if request.method == 'POST':
        email = request.form['email']
        senha = hash_password(request.form['senha'])
        
        conn = get_db_connection()
        usuario = conn.execute('''
            SELECT * FROM usuarios WHERE email = ? AND senha = ?
        ''', (email, senha)).fetchone()
        conn.close()
        
        if usuario:
            session['usuario_id'] = usuario['id']
            session['usuario_nome'] = usuario['nome']
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Email ou senha incorretos!', 'error')
    
    return render_template('login.html')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    """Registro de novo usuário"""
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = hash_password(request.form['senha'])
        telefone = request.form.get('telefone', '')
        
        conn = get_db_connection()
        
        # Verificar se email já existe
        usuario_existente = conn.execute('''
            SELECT id FROM usuarios WHERE email = ?
        ''', (email,)).fetchone()
        
        if usuario_existente:
            flash('Este email já está cadastrado!', 'error')
        else:
            # Criar novo usuário
            conn.execute('''
                INSERT INTO usuarios (nome, email, senha, telefone)
                VALUES (?, ?, ?, ?)
            ''', (nome, email, senha, telefone))
            conn.commit()
            
            # Fazer login automático
            usuario = conn.execute('''
                SELECT * FROM usuarios WHERE email = ?
            ''', (email,)).fetchone()
            
            session['usuario_id'] = usuario['id']
            session['usuario_nome'] = usuario['nome']
            
            flash('Conta criada com sucesso!', 'success')
            conn.close()
            return redirect(url_for('index'))
        
        conn.close()
    
    return render_template('registro.html')

@app.route('/logout')
def logout():
    """Logout do usuário"""
    session.clear()
    flash('Logout realizado com sucesso!', 'info')
    return redirect(url_for('index'))

@app.route('/perfil')
def perfil():
    """Página do perfil do usuário"""
    if 'usuario_id' not in session:
        flash('Faça login para acessar seu perfil!', 'warning')
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Dados do usuário
    usuario = conn.execute('''
        SELECT * FROM usuarios WHERE id = ?
    ''', (session['usuario_id'],)).fetchone()
    
    # Pedidos do usuário
    pedidos = conn.execute('''
        SELECT p.*, COUNT(ip.id) as total_itens
        FROM pedidos p
        LEFT JOIN itens_pedido ip ON p.id = ip.pedido_id
        WHERE p.usuario_id = ?
        GROUP BY p.id
        ORDER BY p.criado_em DESC
        LIMIT 10
    ''', (session['usuario_id'],)).fetchall()
    
    conn.close()
    
    return render_template('perfil.html', usuario=usuario, pedidos=pedidos)

# ROTAS DE CARRINHO E COMPRAS
@app.route('/adicionar_carrinho/<int:produto_id>')
def adicionar_carrinho(produto_id):
    """Adiciona produto ao carrinho"""
    if 'usuario_id' not in session:
        flash('Faça login para adicionar produtos ao carrinho!', 'warning')
        return redirect(url_for('login'))
    
    quantidade = int(request.args.get('quantidade', 1))
    
    conn = get_db_connection()
    
    # Verificar se produto existe e tem estoque
    produto = conn.execute('''
        SELECT * FROM produtos WHERE id = ? AND ativo = 1
    ''', (produto_id,)).fetchone()
    
    if not produto:
        flash('Produto não encontrado!', 'error')
        return redirect(url_for('catalogo'))
    
    if produto['estoque'] < quantidade:
        flash('Estoque insuficiente!', 'error')
        return redirect(url_for('produto_detalhes', produto_id=produto_id))
    
    # Verificar se já existe no carrinho
    item_existente = conn.execute('''
        SELECT * FROM carrinho WHERE usuario_id = ? AND produto_id = ?
    ''', (session['usuario_id'], produto_id)).fetchone()
    
    if item_existente:
        # Atualizar quantidade
        nova_quantidade = item_existente['quantidade'] + quantidade
        if nova_quantidade <= produto['estoque']:
            conn.execute('''
                UPDATE carrinho SET quantidade = ? WHERE id = ?
            ''', (nova_quantidade, item_existente['id']))
        else:
            flash('Quantidade excede o estoque disponível!', 'error')
            conn.close()
            return redirect(url_for('produto_detalhes', produto_id=produto_id))
    else:
        # Adicionar novo item
        conn.execute('''
            INSERT INTO carrinho (usuario_id, produto_id, quantidade)
            VALUES (?, ?, ?)
        ''', (session['usuario_id'], produto_id, quantidade))
    
    conn.commit()
    conn.close()
    
    flash('Produto adicionado ao carrinho!', 'success')
    return redirect(url_for('carrinho'))

@app.route('/carrinho')
def carrinho():
    """Página do carrinho de compras"""
    if 'usuario_id' not in session:
        flash('Faça login para ver seu carrinho!', 'warning')
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    itens = conn.execute('''
        SELECT c.*, p.nome, p.preco, p.imagem, (c.quantidade * p.preco) as subtotal
        FROM carrinho c
        JOIN produtos p ON c.produto_id = p.id
        WHERE c.usuario_id = ?
        ORDER BY c.criado_em DESC
    ''', (session['usuario_id'],)).fetchall()
    
    total = sum(item['subtotal'] for item in itens)
    
    conn.close()
    
    return render_template('carrinho.html', itens=itens, total=total)

@app.route('/remover_carrinho/<int:item_id>')
def remover_carrinho(item_id):
    """Remove item do carrinho"""
    if 'usuario_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    conn.execute('''
        DELETE FROM carrinho WHERE id = ? AND usuario_id = ?
    ''', (item_id, session['usuario_id']))
    conn.commit()
    conn.close()
    
    flash('Item removido do carrinho!', 'info')
    return redirect(url_for('carrinho'))

@app.route('/checkout')
def checkout():
    """Página de finalização da compra"""
    if 'usuario_id' not in session:
        flash('Faça login para finalizar a compra!', 'warning')
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Itens do carrinho
    itens = conn.execute('''
        SELECT c.*, p.nome, p.preco, p.imagem, (c.quantidade * p.preco) as subtotal
        FROM carrinho c
        JOIN produtos p ON c.produto_id = p.id
        WHERE c.usuario_id = ?
    ''', (session['usuario_id'],)).fetchall()
    
    if not itens:
        flash('Seu carrinho está vazio!', 'warning')
        return redirect(url_for('catalogo'))
    
    total = sum(item['subtotal'] for item in itens)
    
    # Dados do usuário
    usuario = conn.execute('''
        SELECT * FROM usuarios WHERE id = ?
    ''', (session['usuario_id'],)).fetchone()
    
    conn.close()
    
    return render_template('checkout.html', itens=itens, total=total, usuario=usuario)

@app.route('/processar_pagamento', methods=['POST'])
def processar_pagamento():
    """Processa o pagamento e finaliza o pedido"""
    if 'usuario_id' not in session:
        return redirect(url_for('login'))
    
    forma_pagamento = request.form['forma_pagamento']
    endereco_entrega = request.form['endereco_entrega']
    
    conn = get_db_connection()
    
    # Buscar itens do carrinho
    itens = conn.execute('''
        SELECT c.*, p.nome, p.preco, p.estoque
        FROM carrinho c
        JOIN produtos p ON c.produto_id = p.id
        WHERE c.usuario_id = ?
    ''', (session['usuario_id'],)).fetchall()
    
    if not itens:
        flash('Carrinho vazio!', 'error')
        return redirect(url_for('carrinho'))
    
    # Verificar estoque
    for item in itens:
        if item['estoque'] < item['quantidade']:
            flash(f'Estoque insuficiente para {item["nome"]}!', 'error')
            conn.close()
            return redirect(url_for('carrinho'))
    
    # Calcular total
    total = sum(item['quantidade'] * item['preco'] for item in itens)
    
    # Criar pedido
    cursor = conn.execute('''
        INSERT INTO pedidos (usuario_id, total, forma_pagamento, endereco_entrega)
        VALUES (?, ?, ?, ?)
    ''', (session['usuario_id'], total, forma_pagamento, endereco_entrega))
    
    pedido_id = cursor.lastrowid
    
    # Adicionar itens do pedido
    for item in itens:
        conn.execute('''
            INSERT INTO itens_pedido (pedido_id, produto_id, quantidade, preco_unitario)
            VALUES (?, ?, ?, ?)
        ''', (pedido_id, item['produto_id'], item['quantidade'], item['preco']))
        
        # Atualizar estoque
        conn.execute('''
            UPDATE produtos SET estoque = estoque - ? WHERE id = ?
        ''', (item['quantidade'], item['produto_id']))
    
    # Limpar carrinho
    conn.execute('''
        DELETE FROM carrinho WHERE usuario_id = ?
    ''', (session['usuario_id'],))
    
    conn.commit()
    conn.close()
    
    flash('Pedido realizado com sucesso!', 'success')
    return redirect(url_for('pedido_confirmacao', pedido_id=pedido_id))

@app.route('/pedido/<int:pedido_id>')
def pedido_confirmacao(pedido_id):
    """Página de confirmação do pedido"""
    if 'usuario_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    pedido = conn.execute('''
        SELECT * FROM pedidos WHERE id = ? AND usuario_id = ?
    ''', (pedido_id, session['usuario_id'])).fetchone()
    
    if not pedido:
        flash('Pedido não encontrado!', 'error')
        return redirect(url_for('perfil'))
    
    itens = conn.execute('''
        SELECT ip.*, p.nome, p.imagem
        FROM itens_pedido ip
        JOIN produtos p ON ip.produto_id = p.id
        WHERE ip.pedido_id = ?
    ''', (pedido_id,)).fetchall()
    
    conn.close()
    
    return render_template('pedido_confirmacao.html', pedido=pedido, itens=itens)

# ROTAS DE SUPORTE E INFORMAÇÕES
@app.route('/contato')
def contato():
    """Página de contato"""
    return render_template('contato.html')

@app.route('/sobre')
def sobre():
    """Página sobre a empresa"""
    return render_template('sobre.html')

@app.route('/horarios')
def horarios():
    """Página de horários de funcionamento"""
    return render_template('horarios.html')

# ROTAS ADMINISTRATIVAS
@app.route('/admin')
@admin_required
def admin_dashboard():
    """Dashboard administrativo"""
    conn = get_db_connection()
    
    # Estatísticas básicas
    total_produtos = conn.execute('SELECT COUNT(*) FROM produtos').fetchone()[0]
    total_usuarios = conn.execute('SELECT COUNT(*) FROM usuarios WHERE is_admin = 0').fetchone()[0]
    total_pedidos = conn.execute('SELECT COUNT(*) FROM pedidos').fetchone()[0]
    total_vendas = conn.execute('SELECT COALESCE(SUM(total), 0) FROM pedidos').fetchone()[0]
    
    # Produtos mais vendidos
    produtos_vendidos = conn.execute('''
        SELECT p.nome, SUM(ip.quantidade) as total_vendido
        FROM produtos p
        JOIN itens_pedido ip ON p.id = ip.produto_id
        GROUP BY p.id, p.nome
        ORDER BY total_vendido DESC
        LIMIT 5
    ''').fetchall()
    
    conn.close()
    
    return render_template('admin/dashboard.html',
                         total_produtos=total_produtos,
                         total_usuarios=total_usuarios,
                         total_pedidos=total_pedidos,
                         total_vendas=total_vendas,
                         produtos_vendidos=produtos_vendidos)

@app.route('/admin/produtos')
@admin_required
def admin_produtos():
    """Lista todos os produtos para administração"""
    conn = get_db_connection()
    
    produtos = conn.execute('''
        SELECT p.*, c.nome as categoria_nome
        FROM produtos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        ORDER BY p.nome
    ''').fetchall()
    
    conn.close()
    
    return render_template('admin/produtos.html', produtos=produtos)

@app.route('/admin/produtos/novo', methods=['GET', 'POST'])
@admin_required
def admin_produto_novo():
    """Criar novo produto"""
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        preco = float(request.form['preco'])
        categoria_id = int(request.form['categoria_id'])
        estoque = int(request.form['estoque'])
        destaque = 'destaque' in request.form
        
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO produtos (nome, descricao, preco, categoria_id, estoque, destaque, ativo)
            VALUES (?, ?, ?, ?, ?, ?, 1)
        ''', (nome, descricao, preco, categoria_id, estoque, destaque))
        conn.commit()
        conn.close()
        
        flash('Produto criado com sucesso!', 'success')
        return redirect(url_for('admin_produtos'))
    
    # GET - mostrar formulário
    conn = get_db_connection()
    categorias = conn.execute('SELECT * FROM categorias WHERE ativa = 1 ORDER BY nome').fetchall()
    conn.close()
    
    return render_template('admin/produto_form.html', categorias=categorias, produto=None)

@app.route('/admin/produtos/<int:produto_id>/editar', methods=['GET', 'POST'])
@admin_required
def admin_produto_editar(produto_id):
    """Editar produto existente"""
    conn = get_db_connection()
    
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        preco = float(request.form['preco'])
        categoria_id = int(request.form['categoria_id'])
        estoque = int(request.form['estoque'])
        destaque = 'destaque' in request.form
        ativo = 'ativo' in request.form
        
        conn.execute('''
            UPDATE produtos SET nome = ?, descricao = ?, preco = ?, categoria_id = ?, 
                              estoque = ?, destaque = ?, ativo = ?
            WHERE id = ?
        ''', (nome, descricao, preco, categoria_id, estoque, destaque, ativo, produto_id))
        conn.commit()
        conn.close()
        
        flash('Produto atualizado com sucesso!', 'success')
        return redirect(url_for('admin_produtos'))
    
    # GET - mostrar formulário preenchido
    produto = conn.execute('SELECT * FROM produtos WHERE id = ?', (produto_id,)).fetchone()
    categorias = conn.execute('SELECT * FROM categorias WHERE ativa = 1 ORDER BY nome').fetchall()
    conn.close()
    
    if not produto:
        flash('Produto não encontrado!', 'error')
        return redirect(url_for('admin_produtos'))
    
    return render_template('admin/produto_form.html', categorias=categorias, produto=produto)

@app.route('/admin/produtos/<int:produto_id>/deletar', methods=['POST'])
@admin_required
def admin_produto_deletar(produto_id):
    """Deletar produto"""
    conn = get_db_connection()
    conn.execute('DELETE FROM produtos WHERE id = ?', (produto_id,))
    conn.commit()
    conn.close()
    
    flash('Produto deletado com sucesso!', 'success')
    return redirect(url_for('admin_produtos'))

@app.route('/admin/categorias')
@admin_required
def admin_categorias():
    """Gerenciar categorias"""
    conn = get_db_connection()
    categorias = conn.execute('''
        SELECT c.*, COUNT(p.id) as total_produtos
        FROM categorias c
        LEFT JOIN produtos p ON c.id = p.categoria_id
        GROUP BY c.id
        ORDER BY c.nome
    ''').fetchall()
    conn.close()
    
    return render_template('admin/categorias.html', categorias=categorias)

@app.route('/admin/categorias/nova', methods=['GET', 'POST'])
@admin_required
def admin_categoria_nova():
    """Criar nova categoria"""
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        icone = request.form['icone']
        
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO categorias (nome, descricao, icone, ativa)
            VALUES (?, ?, ?, 1)
        ''', (nome, descricao, icone))
        conn.commit()
        conn.close()
        
        flash('Categoria criada com sucesso!', 'success')
        return redirect(url_for('admin_categorias'))
    
    return render_template('admin/categoria_form.html', categoria=None)

@app.route('/admin/categorias/<int:categoria_id>/editar', methods=['POST'])
@admin_required
def admin_categoria_editar(categoria_id):
    """Editar categoria existente"""
    nome = request.form['nome']
    descricao = request.form['descricao']
    icone = request.form['icone']
    
    conn = get_db_connection()
    conn.execute('''
        UPDATE categorias SET nome = ?, descricao = ?, icone = ?
        WHERE id = ?
    ''', (nome, descricao, icone, categoria_id))
    conn.commit()
    conn.close()
    
    flash('Categoria atualizada com sucesso!', 'success')
    return redirect(url_for('admin_categorias'))

@app.route('/admin/categorias/<int:categoria_id>/deletar', methods=['POST'])
@admin_required
def admin_categoria_deletar(categoria_id):
    """Deletar categoria"""
    conn = get_db_connection()
    
    # Verificar se há produtos nesta categoria
    produtos_count = conn.execute('''
        SELECT COUNT(*) FROM produtos WHERE categoria_id = ?
    ''', (categoria_id,)).fetchone()[0]
    
    if produtos_count > 0:
        flash(f'Não é possível deletar categoria com {produtos_count} produto(s) associado(s)!', 'error')
    else:
        conn.execute('DELETE FROM categorias WHERE id = ?', (categoria_id,))
        conn.commit()
        flash('Categoria deletada com sucesso!', 'success')
    
    conn.close()
    return redirect(url_for('admin_categorias'))

@app.route('/admin/criar-admin', methods=['GET', 'POST'])
def criar_admin():
    """Criar primeiro usuário administrador (apenas se não existir nenhum)"""
    conn = get_db_connection()
    admin_existente = conn.execute('SELECT COUNT(*) FROM usuarios WHERE is_admin = 1').fetchone()[0]
    
    if admin_existente > 0:
        flash('Já existe um administrador cadastrado!', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = hash_password(request.form['senha'])
        
        # Verificar se email já existe
        usuario_existente = conn.execute('SELECT id FROM usuarios WHERE email = ?', (email,)).fetchone()
        
        if usuario_existente:
            flash('Este email já está cadastrado!', 'error')
        else:
            # Criar admin
            conn.execute('''
                INSERT INTO usuarios (nome, email, senha, is_admin)
                VALUES (?, ?, ?, 1)
            ''', (nome, email, senha))
            conn.commit()
            
            flash('Administrador criado com sucesso!', 'success')
            conn.close()
            return redirect(url_for('login'))
    
    conn.close()
    return render_template('admin/criar_admin.html')

if __name__ == '__main__':
    init_db()
    print("💕 Iniciando Amago com Cheiro de Amor")
    
    # Configuração para produção vs desenvolvimento
    import os
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    # Tratamento robusto da porta
    try:
        port_env = os.environ.get('PORT', '5000')
        port_clean = ''.join(filter(str.isdigit, str(port_env)))
        port = int(port_clean) if port_clean else 5000
    except (ValueError, TypeError):
        port = 5000
    
    print(f"🔗 Acesse: http://localhost:{port}")
    app.run(debug=debug_mode, host='0.0.0.0', port=port)