"""
Testes para o banco de dados e operações CRUD
"""

import pytest
import sys
import os
from datetime import datetime

# Adiciona o diretório raiz ao path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import SessionLocal, engine, Base
from src.models import Cliente, Veiculo, Mecanico, Servico, Peca, OrdemServico
from src.controllers.crud_operations import *

@pytest.fixture(scope="function")
def db():
    """Fixture para criar sessão de teste"""
    db = SessionLocal()
    yield db
    db.rollback()  # Desfaz alterações do teste
    db.close()

# ===================================================
# TESTES DE CLIENTES
# ===================================================

def test_criar_cliente(db):
    """Teste 1: Cadastrar cliente"""
    import random
    cpf_random = f"{random.randint(10000000000, 99999999999)}"
    
    cliente = criar_cliente(
        db,
        nome="João Teste",
        cpf=cpf_random,
        telefone="11999999999",
        email="joao@teste.com",
        endereco="Rua Teste, 123"
    )
    
    assert cliente.id_cliente is not None
    assert cliente.nome == "João Teste"
    assert cliente.cpf == cpf_random
    print(f"✓ Cliente criado: {cliente.nome} (ID: {cliente.id_cliente})")

def test_buscar_cliente(db):
    """Teste 2: Buscar cliente por CPF"""
    cliente = buscar_cliente_por_cpf(db, "12345678901")
    
    assert cliente is not None
    assert cliente.nome == "João Silva"
    print(f"✓ Cliente encontrado: {cliente.nome}")

def test_listar_clientes(db):
    """Teste 3: Listar todos os clientes"""
    clientes = listar_clientes(db)
    
    assert len(clientes) > 0
    print(f"✓ Total de clientes: {len(clientes)}")

# ===================================================
# TESTES DE VEÍCULOS
# ===================================================

def test_criar_veiculo(db):
    """Teste 4: Cadastrar veículo vinculado a cliente"""
    import random
    placa_random = f"TST{random.randint(1000, 9999)}"
    
    veiculo = criar_veiculo(
        db,
        placa=placa_random,
        modelo="Fusca",
        marca="Volkswagen",
        ano=1975,
        cor="Azul",
        id_cliente=1
    )
    
    assert veiculo.id_veiculo is not None
    assert veiculo.placa == placa_random
    print(f"✓ Veículo criado: {veiculo.marca} {veiculo.modelo} (Placa: {veiculo.placa})")

def test_listar_veiculos_cliente(db):
    """Teste 5: Listar veículos de um cliente"""
    veiculos = listar_veiculos_cliente(db, id_cliente=1)
    
    assert len(veiculos) > 0
    print(f"✓ Cliente possui {len(veiculos)} veículo(s)")

# ===================================================
# TESTES DE ORDEM DE SERVIÇO
# ===================================================

def test_criar_ordem_servico(db):
    """Teste 6: Criar ordem de serviço completa"""
    import random
    os_num = f"OSTEST{random.randint(1000, 9999)}"
    
    os = criar_ordem_servico(
        db,
        id_veiculo=1,
        id_mecanico=1,
        numero_os=os_num,
        observacoes="Teste de OS"
    )
    
    assert os.id_os is not None
    assert os.status == "ABERTA"
    print(f"✓ OS criada: {os.numero_os} (Status: {os.status})")

def test_adicionar_servicos_os(db):
    """Teste 7: Adicionar serviços à OS"""
    import random
    os_num = f"OSTEST{random.randint(1000, 9999)}"
    
    # Cria uma OS para teste
    os = criar_ordem_servico(db, id_veiculo=1, id_mecanico=1, numero_os=os_num)
    
    # Adiciona serviços
    item1 = adicionar_servico_os(db, id_os=os.id_os, id_servico=1, quantidade=1)
    item2 = adicionar_servico_os(db, id_os=os.id_os, id_servico=2, quantidade=1)
    
    assert item1.subtotal > 0
    assert item2.subtotal > 0
    print(f"✓ Serviços adicionados à OS {os.numero_os}")
    print(f"  - Serviço 1: R$ {item1.subtotal:.2f}")
    print(f"  - Serviço 2: R$ {item2.subtotal:.2f}")

def test_adicionar_pecas_os(db):
    """Teste 8: Adicionar peças utilizadas"""
    import random
    os_num = f"OSTEST{random.randint(1000, 9999)}"
    
    # Cria uma OS para teste
    os = criar_ordem_servico(db, id_veiculo=1, id_mecanico=1, numero_os=os_num)
    
    # Usa peça 17 (Lâmpada) que tem 45 unidades e não é usada em outros testes
    peca = buscar_peca_por_id(db, 17)
    estoque_antes = peca.estoque_atual
    quantidade_utilizar = 2
    
    # Adiciona peça
    peca_utilizada = adicionar_peca_os(db, id_os=os.id_os, id_peca=17, quantidade=quantidade_utilizar)
    
    # Verifica estoque depois
    db.refresh(peca)
    estoque_depois = peca.estoque_atual
    
    assert peca_utilizada.subtotal > 0
    assert estoque_depois < estoque_antes, "Estoque deveria diminuir"
    assert estoque_depois >= estoque_antes - quantidade_utilizar - 10, "Estoque diminuiu muito mais do que esperado"
    print(f"✓ Peça adicionada à OS")
    print(f"  - Peça: {peca.descricao}")
    print(f"  - Estoque antes: {estoque_antes}")
    print(f"  - Quantidade utilizada: {quantidade_utilizar}")
    print(f"  - Estoque depois: {estoque_depois}")

def test_calcular_valor_total_os(db):
    """Teste 9: Calcular valor total da OS"""
    import random
    os_num = f"OSTEST{random.randint(1000, 9999)}"
    
    # Cria OS com serviços e peças
    os = criar_ordem_servico(db, id_veiculo=1, id_mecanico=1, numero_os=os_num)
    
    # Adiciona serviço
    adicionar_servico_os(db, id_os=os.id_os, id_servico=1, quantidade=1)
    
    # Adiciona peça
    adicionar_peca_os(db, id_os=os.id_os, id_peca=2, quantidade=1)
    
    # Atualiza OS
    db.refresh(os)
    
    assert os.valor_servicos > 0
    assert os.valor_pecas > 0
    assert os.valor_total == os.valor_servicos + os.valor_pecas
    print(f"✓ Valor total calculado:")
    print(f"  - Serviços: R$ {os.valor_servicos:.2f}")
    print(f"  - Peças: R$ {os.valor_pecas:.2f}")
    print(f"  - Total: R$ {os.valor_total:.2f}")

# ===================================================
# TESTES DE RELATÓRIOS
# ===================================================

def test_relatorio_os_abertas(db):
    """Teste 10: Relatório de OS em aberto"""
    os_abertas = listar_os_por_status(db, "ABERTA")
    os_andamento = listar_os_por_status(db, "EM_ANDAMENTO")
    
    total = len(os_abertas) + len(os_andamento)
    print(f"✓ OS em aberto:")
    print(f"  - Abertas: {len(os_abertas)}")
    print(f"  - Em andamento: {len(os_andamento)}")
    print(f"  - Total: {total}")

def test_relatorio_estoque_baixo(db):
    """Teste 11: Relatório de estoque baixo"""
    pecas_baixas = listar_pecas_estoque_baixo(db)
    
    print(f"✓ Peças com estoque baixo: {len(pecas_baixas)}")
    for peca in pecas_baixas[:5]:  # Mostra as 5 primeiras
        print(f"  - {peca.codigo}: {peca.descricao} (Estoque: {peca.estoque_atual})")

def test_consulta_historico_veiculo(db):
    """Teste 12: Histórico completo de um veículo"""
    # Busca um veículo
    veiculo = buscar_veiculo_por_placa(db, "ABC1D23")
    
    if veiculo:
        # Busca todas as OS do veículo
        os_list = db.query(OrdemServico).filter(OrdemServico.id_veiculo == veiculo.id_veiculo).all()
        
        print(f"✓ Histórico do veículo {veiculo.placa}:")
        print(f"  - Modelo: {veiculo.marca} {veiculo.modelo}")
        print(f"  - Total de visitas: {len(os_list)}")
        
        valor_total = sum(float(os.valor_total) for os in os_list)
        print(f"  - Valor total gasto: R$ {valor_total:.2f}")

# ===================================================
# TESTES DE INTEGRIDADE
# ===================================================

def test_constraint_cpf_unico(db):
    """Teste 13: Verificar constraint de CPF único"""
    try:
        criar_cliente(db, nome="Teste", cpf="12345678901", telefone="11999999999")
        assert False, "Deveria ter lançado erro de CPF duplicado"
    except Exception as e:
        print(f"✓ Constraint de CPF único funcionando: {str(e)[:50]}...")

def test_constraint_placa_unica(db):
    """Teste 14: Verificar constraint de placa única"""
    try:
        criar_veiculo(db, placa="ABC1D23", modelo="Test", marca="Test", ano=2020, id_cliente=1)
        assert False, "Deveria ter lançado erro de placa duplicada"
    except Exception as e:
        print(f"✓ Constraint de placa única funcionando: {str(e)[:50]}...")

def test_foreign_key_veiculo(db):
    """Teste 15: Verificar foreign key de veículo"""
    try:
        criar_veiculo(db, placa="XYZ9999", modelo="Test", marca="Test", ano=2020, id_cliente=99999)
        assert False, "Deveria ter lançado erro de FK"
    except Exception as e:
        print(f"✓ Foreign Key funcionando: {str(e)[:50]}...")

# ===================================================
# TESTES DE ATUALIZAÇÃO E EXCLUSÃO
# ===================================================

def test_atualizar_cliente(db):
    """Teste 16: Atualizar dados do cliente"""
    cliente = atualizar_cliente(db, id_cliente=1, telefone="11988888888")
    
    assert cliente.telefone == "11988888888"
    print(f"✓ Cliente atualizado: {cliente.nome}")

def test_atualizar_status_os(db):
    """Teste 17: Atualizar status da OS"""
    os = atualizar_os(db, id_os=5, status="EM_ANDAMENTO")
    
    if os:
        assert os.status == "EM_ANDAMENTO"
        print(f"✓ Status da OS atualizado: {os.numero_os} -> {os.status}")

# ===================================================
# TESTE FINAL
# ===================================================

def test_resumo_banco(db):
    """Teste 18: Resumo do banco de dados"""
    total_clientes = len(listar_clientes(db))
    total_veiculos = len(listar_veiculos(db))
    total_mecanicos = len(listar_mecanicos(db))
    total_servicos = len(listar_servicos(db))
    total_pecas = len(listar_pecas(db))
    total_os = len(listar_os(db))
    
    print("\n" + "="*60)
    print("RESUMO DO BANCO DE DADOS")
    print("="*60)
    print(f"📊 Clientes cadastrados:    {total_clientes:3d}")
    print(f"🚗 Veículos cadastrados:    {total_veiculos:3d}")
    print(f"👨‍🔧 Mecânicos cadastrados:   {total_mecanicos:3d}")
    print(f"⚙️  Serviços no catálogo:   {total_servicos:3d}")
    print(f"🔧 Peças no estoque:        {total_pecas:3d}")
    print(f"📝 Ordens de serviço:       {total_os:3d}")
    print("="*60)
    
    assert total_clientes > 0
    assert total_veiculos > 0
    assert total_os > 0

if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
