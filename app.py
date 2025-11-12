"""
Sistema de Gerenciamento de Oficina Mecânica
Interface Web com Flask
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from datetime import datetime
from src.database import SessionLocal
from src.controllers.crud_operations import (
    # Clientes
    criar_cliente, buscar_cliente_por_id, listar_clientes, atualizar_cliente, deletar_cliente,
    # Veículos
    criar_veiculo, buscar_veiculo_por_placa, listar_veiculos_cliente, listar_veiculos,
    # Mecânicos
    criar_mecanico, buscar_mecanico_por_id, listar_mecanicos,
    # Serviços
    criar_servico, buscar_servico_por_id, listar_servicos,
    # Peças
    criar_peca, buscar_peca_por_id, listar_pecas, listar_pecas_estoque_baixo,
    # Ordens de Serviço
    criar_ordem_servico, buscar_os_por_id, listar_os, listar_os_por_status,
    adicionar_servico_os, adicionar_peca_os, atualizar_os
)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'oficina-mecanica-2024'

# =====================================================
# ROTAS - PÁGINA PRINCIPAL
# =====================================================

@app.route('/')
def index():
    """Página inicial com dashboard"""
    db = SessionLocal()
    try:
        total_clientes = len(listar_clientes(db))
        total_veiculos = len(listar_veiculos(db))
        total_mecanicos = len(listar_mecanicos(db))
        total_os = len(listar_os(db))
        
        os_abertas = len(listar_os_por_status(db, 'ABERTA'))
        os_andamento = len(listar_os_por_status(db, 'EM_ANDAMENTO'))
        os_concluidas = len(listar_os_por_status(db, 'CONCLUIDA'))
        
        pecas_baixas = len(listar_pecas_estoque_baixo(db))
        
        return render_template('index.html',
                             total_clientes=total_clientes,
                             total_veiculos=total_veiculos,
                             total_mecanicos=total_mecanicos,
                             total_os=total_os,
                             os_abertas=os_abertas,
                             os_andamento=os_andamento,
                             os_concluidas=os_concluidas,
                             pecas_baixas=pecas_baixas)
    finally:
        db.close()

# =====================================================
# ROTAS - CLIENTES
# =====================================================

@app.route('/clientes')
def clientes():
    """Lista todos os clientes"""
    db = SessionLocal()
    try:
        todos_clientes = listar_clientes(db)
        return render_template('clientes.html', clientes=todos_clientes)
    finally:
        db.close()

@app.route('/clientes/novo', methods=['GET', 'POST'])
def novo_cliente():
    """Cadastra novo cliente"""
    if request.method == 'POST':
        db = SessionLocal()
        try:
            nome = request.form['nome']
            cpf = request.form['cpf']
            telefone = request.form['telefone']
            email = request.form.get('email', '')
            endereco = request.form.get('endereco', '')
            
            criar_cliente(db, nome, cpf, telefone, email, endereco)
            return redirect(url_for('clientes'))
        except Exception as e:
            return jsonify({'error': str(e)}), 400
        finally:
            db.close()
    
    return render_template('cliente_form.html')

@app.route('/clientes/<int:id>')
def detalhes_cliente(id):
    """Exibe detalhes do cliente"""
    db = SessionLocal()
    try:
        cliente = buscar_cliente_por_id(db, id)
        if not cliente:
            return "Cliente não encontrado", 404
        
        veiculos = listar_veiculos_cliente(db, id)
        return render_template('cliente_detalhes.html', cliente=cliente, veiculos=veiculos)
    finally:
        db.close()

@app.route('/clientes/<int:id>/editar', methods=['GET', 'POST'])
def editar_cliente(id):
    """Edita cliente"""
    db = SessionLocal()
    try:
        cliente = buscar_cliente_por_id(db, id)
        if not cliente:
            return "Cliente não encontrado", 404
        
        if request.method == 'POST':
            nome = request.form['nome']
            telefone = request.form['telefone']
            email = request.form.get('email', '')
            endereco = request.form.get('endereco', '')
            
            atualizar_cliente(db, id, nome=nome, telefone=telefone, email=email, endereco=endereco)
            return redirect(url_for('detalhes_cliente', id=id))
        
        return render_template('cliente_form.html', cliente=cliente)
    finally:
        db.close()

@app.route('/clientes/<int:id>/deletar', methods=['POST'])
def deletar_cliente_route(id):
    """Deleta cliente"""
    db = SessionLocal()
    try:
        if deletar_cliente(db, id):
            return redirect(url_for('clientes'))
        return "Erro ao deletar cliente", 400
    finally:
        db.close()

# =====================================================
# ROTAS - VEÍCULOS
# =====================================================

@app.route('/veiculos')
def veiculos():
    """Lista todos os veículos"""
    db = SessionLocal()
    try:
        todos_veiculos = listar_veiculos(db)
        veiculos_com_cliente = []
        for v in todos_veiculos:
            cliente = buscar_cliente_por_id(db, v.id_cliente)
            veiculos_com_cliente.append({
                'veiculo': v,
                'cliente': cliente
            })
        return render_template('veiculos.html', veiculos=veiculos_com_cliente)
    finally:
        db.close()

@app.route('/veiculos/novo', methods=['GET', 'POST'])
def novo_veiculo():
    """Cadastra novo veículo"""
    db = SessionLocal()
    try:
        if request.method == 'POST':
            placa = request.form['placa'].upper()
            modelo = request.form['modelo']
            marca = request.form['marca']
            ano = int(request.form['ano'])
            id_cliente = int(request.form['id_cliente'])
            cor = request.form.get('cor', '')
            
            criar_veiculo(db, placa, modelo, marca, ano, id_cliente, cor)
            return redirect(url_for('veiculos'))
        
        clientes = listar_clientes(db)
        return render_template('veiculo_form.html', clientes=clientes)
    finally:
        db.close()

@app.route('/veiculos/<string:placa>')
def detalhes_veiculo(placa):
    """Exibe detalhes do veículo"""
    db = SessionLocal()
    try:
        veiculo = buscar_veiculo_por_placa(db, placa)
        if not veiculo:
            return "Veículo não encontrado", 404
        
        cliente = buscar_cliente_por_id(db, veiculo.id_cliente)
        return render_template('veiculo_detalhes.html', veiculo=veiculo, cliente=cliente)
    finally:
        db.close()

# =====================================================
# ROTAS - ORDENS DE SERVIÇO
# =====================================================

@app.route('/ordens-servico')
def ordens_servico():
    """Lista todas as OS"""
    db = SessionLocal()
    try:
        todas_os = listar_os(db)
        os_com_dados = []
        for os in todas_os:
            from src.models import Veiculo
            veiculo = db.query(Veiculo).filter(Veiculo.id_veiculo == os.id_veiculo).first()
            mecanico = buscar_mecanico_por_id(db, os.id_mecanico)
            os_com_dados.append({
                'os': os,
                'veiculo': veiculo,
                'mecanico': mecanico
            })
        return render_template('ordens_servico.html', ordens=os_com_dados)
    finally:
        db.close()

@app.route('/ordens-servico/nova', methods=['GET', 'POST'])
def nova_os():
    """Cria nova OS"""
    db = SessionLocal()
    try:
        if request.method == 'POST':
            id_veiculo = int(request.form['id_veiculo'])
            id_mecanico = int(request.form['id_mecanico'])
            numero_os = request.form.get('numero_os', '')
            observacoes = request.form.get('observacoes', '')
            
            os = criar_ordem_servico(db, id_veiculo, id_mecanico, numero_os, observacoes)
            return redirect(url_for('detalhes_os', id=os.id_os))
        
        veiculos = listar_veiculos(db)
        mecanicos = listar_mecanicos(db)
        return render_template('os_form.html', veiculos=veiculos, mecanicos=mecanicos)
    finally:
        db.close()

@app.route('/ordens-servico/<int:id>')
def detalhes_os(id):
    """Exibe detalhes da OS"""
    db = SessionLocal()
    try:
        from src.models import Veiculo, ItemOS, PecaUtilizada
        os = buscar_os_por_id(db, id)
        if not os:
            return "OS não encontrada", 404
        
        veiculo = db.query(Veiculo).filter(Veiculo.id_veiculo == os.id_veiculo).first()
        mecanico = buscar_mecanico_por_id(db, os.id_mecanico)
        cliente = buscar_cliente_por_id(db, veiculo.id_cliente) if veiculo else None
        
        itens = db.query(ItemOS).filter(ItemOS.id_os == id).all()
        pecas_utilizadas = db.query(PecaUtilizada).filter(PecaUtilizada.id_os == id).all()
        
        itens_com_servico = []
        for item in itens:
            servico = buscar_servico_por_id(db, item.id_servico)
            itens_com_servico.append({'item': item, 'servico': servico})
        
        pecas_com_dados = []
        for peca_util in pecas_utilizadas:
            peca = buscar_peca_por_id(db, peca_util.id_peca)
            pecas_com_dados.append({'peca_utilizada': peca_util, 'peca': peca})
        
        servicos_disponiveis = listar_servicos(db)
        pecas_disponiveis = listar_pecas(db)
        
        return render_template('os_detalhes.html', 
                             os=os, 
                             veiculo=veiculo, 
                             mecanico=mecanico,
                             cliente=cliente,
                             itens=itens_com_servico,
                             pecas_utilizadas=pecas_com_dados,
                             servicos_disponiveis=servicos_disponiveis,
                             pecas_disponiveis=pecas_disponiveis)
    finally:
        db.close()

@app.route('/ordens-servico/<int:id>/adicionar-servico', methods=['POST'])
def adicionar_servico_route(id):
    """Adiciona serviço à OS"""
    db = SessionLocal()
    try:
        id_servico = int(request.form['id_servico'])
        quantidade = int(request.form.get('quantidade', 1))
        
        adicionar_servico_os(db, id, id_servico, quantidade)
        return redirect(url_for('detalhes_os', id=id))
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    finally:
        db.close()

@app.route('/ordens-servico/<int:id>/adicionar-peca', methods=['POST'])
def adicionar_peca_route(id):
    """Adiciona peça à OS"""
    db = SessionLocal()
    try:
        id_peca = int(request.form['id_peca'])
        quantidade = int(request.form['quantidade'])
        
        adicionar_peca_os(db, id, id_peca, quantidade)
        return redirect(url_for('detalhes_os', id=id))
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    finally:
        db.close()

@app.route('/ordens-servico/<int:id>/atualizar-status', methods=['POST'])
def atualizar_status_route(id):
    """Atualiza status da OS"""
    db = SessionLocal()
    try:
        status = request.form['status']
        data_conclusao = datetime.now() if status == 'CONCLUIDA' else None
        
        atualizar_os(db, id, status=status, data_conclusao=data_conclusao)
        return redirect(url_for('detalhes_os', id=id))
    finally:
        db.close()

# =====================================================
# ROTAS - MECÂNICOS, SERVIÇOS E PEÇAS
# =====================================================

@app.route('/mecanicos')
def mecanicos():
    """Lista mecânicos"""
    db = SessionLocal()
    try:
        todos_mecanicos = listar_mecanicos(db)
        return render_template('mecanicos.html', mecanicos=todos_mecanicos)
    finally:
        db.close()

@app.route('/servicos')
def servicos():
    """Lista serviços"""
    db = SessionLocal()
    try:
        todos_servicos = listar_servicos(db)
        return render_template('servicos.html', servicos=todos_servicos)
    finally:
        db.close()

@app.route('/pecas')
def pecas():
    """Lista peças"""
    db = SessionLocal()
    try:
        todas_pecas = listar_pecas(db)
        pecas_baixas = listar_pecas_estoque_baixo(db)
        return render_template('pecas.html', pecas=todas_pecas, pecas_baixas=pecas_baixas)
    finally:
        db.close()

# =====================================================
# ROTAS - RELATÓRIOS
# =====================================================

@app.route('/relatorios')
def relatorios():
    """Página de relatórios"""
    db = SessionLocal()
    try:
        os_abertas = listar_os_por_status(db, 'ABERTA')
        os_andamento = listar_os_por_status(db, 'EM_ANDAMENTO')
        os_concluidas = listar_os_por_status(db, 'CONCLUIDA')
        pecas_baixas = listar_pecas_estoque_baixo(db)
        
        from src.models import Veiculo
        
        os_abertas_com_dados = []
        for os in os_abertas:
            veiculo = db.query(Veiculo).filter(Veiculo.id_veiculo == os.id_veiculo).first()
            mecanico = buscar_mecanico_por_id(db, os.id_mecanico)
            os_abertas_com_dados.append({'os': os, 'veiculo': veiculo, 'mecanico': mecanico})
        
        return render_template('relatorios.html',
                             os_abertas=os_abertas_com_dados,
                             os_andamento=os_andamento,
                             os_concluidas=os_concluidas,
                             pecas_baixas=pecas_baixas)
    finally:
        db.close()

# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":
    print("🚀 Iniciando servidor Flask...")
    print("📍 Acesse: http://localhost:5000")
    print("🛑 Pressione CTRL+C para parar\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
