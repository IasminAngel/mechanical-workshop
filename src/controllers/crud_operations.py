"""
CRUD Operations para todas as entidades
"""

from sqlalchemy.orm import Session
from typing import List, Optional
from ..models import Cliente, Veiculo, Mecanico, Servico, Peca, OrdemServico, ItemOS, PecaUtilizada

# ===================================================
# CRUD - CLIENTES
# ===================================================

def criar_cliente(db: Session, nome: str, cpf: str, telefone: str, email: str = None, endereco: str = None) -> Cliente:
    """Cria um novo cliente"""
    cliente = Cliente(nome=nome, cpf=cpf, telefone=telefone, email=email, endereco=endereco)
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente

def buscar_cliente_por_id(db: Session, id_cliente: int) -> Optional[Cliente]:
    """Busca cliente por ID"""
    return db.query(Cliente).filter(Cliente.id_cliente == id_cliente).first()

def buscar_cliente_por_cpf(db: Session, cpf: str) -> Optional[Cliente]:
    """Busca cliente por CPF"""
    return db.query(Cliente).filter(Cliente.cpf == cpf).first()

def listar_clientes(db: Session, skip: int = 0, limit: int = 100) -> List[Cliente]:
    """Lista todos os clientes"""
    return db.query(Cliente).offset(skip).limit(limit).all()

def atualizar_cliente(db: Session, id_cliente: int, **kwargs) -> Optional[Cliente]:
    """Atualiza dados do cliente"""
    cliente = buscar_cliente_por_id(db, id_cliente)
    if cliente:
        for key, value in kwargs.items():
            if hasattr(cliente, key):
                setattr(cliente, key, value)
        db.commit()
        db.refresh(cliente)
    return cliente

def deletar_cliente(db: Session, id_cliente: int) -> bool:
    """Deleta um cliente"""
    cliente = buscar_cliente_por_id(db, id_cliente)
    if cliente:
        db.delete(cliente)
        db.commit()
        return True
    return False

# ===================================================
# CRUD - VEÍCULOS
# ===================================================

def criar_veiculo(db: Session, placa: str, modelo: str, marca: str, ano: int, id_cliente: int, cor: str = None) -> Veiculo:
    """Cria um novo veículo"""
    veiculo = Veiculo(placa=placa, modelo=modelo, marca=marca, ano=ano, cor=cor, id_cliente=id_cliente)
    db.add(veiculo)
    db.commit()
    db.refresh(veiculo)
    return veiculo

def buscar_veiculo_por_id(db: Session, id_veiculo: int) -> Optional[Veiculo]:
    """Busca veículo por ID"""
    return db.query(Veiculo).filter(Veiculo.id_veiculo == id_veiculo).first()

def buscar_veiculo_por_placa(db: Session, placa: str) -> Optional[Veiculo]:
    """Busca veículo por placa"""
    return db.query(Veiculo).filter(Veiculo.placa == placa).first()

def listar_veiculos_cliente(db: Session, id_cliente: int) -> List[Veiculo]:
    """Lista veículos de um cliente"""
    return db.query(Veiculo).filter(Veiculo.id_cliente == id_cliente).all()

def listar_veiculos(db: Session, skip: int = 0, limit: int = 100) -> List[Veiculo]:
    """Lista todos os veículos"""
    return db.query(Veiculo).offset(skip).limit(limit).all()

def atualizar_veiculo(db: Session, id_veiculo: int, **kwargs) -> Optional[Veiculo]:
    """Atualiza dados do veículo"""
    veiculo = buscar_veiculo_por_id(db, id_veiculo)
    if veiculo:
        for key, value in kwargs.items():
            if hasattr(veiculo, key):
                setattr(veiculo, key, value)
        db.commit()
        db.refresh(veiculo)
    return veiculo

def deletar_veiculo(db: Session, id_veiculo: int) -> bool:
    """Deleta um veículo"""
    veiculo = buscar_veiculo_por_id(db, id_veiculo)
    if veiculo:
        db.delete(veiculo)
        db.commit()
        return True
    return False

# ===================================================
# CRUD - MECÂNICOS
# ===================================================

def criar_mecanico(db: Session, nome: str, cpf: str, telefone: str, especialidade: str = None, salario: float = None) -> Mecanico:
    """Cria um novo mecânico"""
    mecanico = Mecanico(nome=nome, cpf=cpf, telefone=telefone, especialidade=especialidade, salario=salario)
    db.add(mecanico)
    db.commit()
    db.refresh(mecanico)
    return mecanico

def buscar_mecanico_por_id(db: Session, id_mecanico: int) -> Optional[Mecanico]:
    """Busca mecânico por ID"""
    return db.query(Mecanico).filter(Mecanico.id_mecanico == id_mecanico).first()

def listar_mecanicos(db: Session, skip: int = 0, limit: int = 100) -> List[Mecanico]:
    """Lista todos os mecânicos"""
    return db.query(Mecanico).offset(skip).limit(limit).all()

def atualizar_mecanico(db: Session, id_mecanico: int, **kwargs) -> Optional[Mecanico]:
    """Atualiza dados do mecânico"""
    mecanico = buscar_mecanico_por_id(db, id_mecanico)
    if mecanico:
        for key, value in kwargs.items():
            if hasattr(mecanico, key):
                setattr(mecanico, key, value)
        db.commit()
        db.refresh(mecanico)
    return mecanico

def deletar_mecanico(db: Session, id_mecanico: int) -> bool:
    """Deleta um mecânico"""
    mecanico = buscar_mecanico_por_id(db, id_mecanico)
    if mecanico:
        db.delete(mecanico)
        db.commit()
        return True
    return False

# ===================================================
# CRUD - SERVIÇOS
# ===================================================

def criar_servico(db: Session, descricao: str, valor: float, tempo_estimado: int = None, categoria: str = None) -> Servico:
    """Cria um novo serviço"""
    servico = Servico(descricao=descricao, valor=valor, tempo_estimado=tempo_estimado, categoria=categoria)
    db.add(servico)
    db.commit()
    db.refresh(servico)
    return servico

def buscar_servico_por_id(db: Session, id_servico: int) -> Optional[Servico]:
    """Busca serviço por ID"""
    return db.query(Servico).filter(Servico.id_servico == id_servico).first()

def listar_servicos(db: Session, skip: int = 0, limit: int = 100) -> List[Servico]:
    """Lista todos os serviços"""
    return db.query(Servico).offset(skip).limit(limit).all()

def atualizar_servico(db: Session, id_servico: int, **kwargs) -> Optional[Servico]:
    """Atualiza dados do serviço"""
    servico = buscar_servico_por_id(db, id_servico)
    if servico:
        for key, value in kwargs.items():
            if hasattr(servico, key):
                setattr(servico, key, value)
        db.commit()
        db.refresh(servico)
    return servico

def deletar_servico(db: Session, id_servico: int) -> bool:
    """Deleta um serviço"""
    servico = buscar_servico_por_id(db, id_servico)
    if servico:
        db.delete(servico)
        db.commit()
        return True
    return False

# ===================================================
# CRUD - PEÇAS
# ===================================================

def criar_peca(db: Session, codigo: str, descricao: str, valor_unitario: float, estoque_atual: int = 0, estoque_minimo: int = 5, marca: str = None) -> Peca:
    """Cria uma nova peça"""
    peca = Peca(codigo=codigo, descricao=descricao, valor_unitario=valor_unitario, 
                estoque_atual=estoque_atual, estoque_minimo=estoque_minimo, marca=marca)
    db.add(peca)
    db.commit()
    db.refresh(peca)
    return peca

def buscar_peca_por_id(db: Session, id_peca: int) -> Optional[Peca]:
    """Busca peça por ID"""
    return db.query(Peca).filter(Peca.id_peca == id_peca).first()

def buscar_peca_por_codigo(db: Session, codigo: str) -> Optional[Peca]:
    """Busca peça por código"""
    return db.query(Peca).filter(Peca.codigo == codigo).first()

def listar_pecas(db: Session, skip: int = 0, limit: int = 100) -> List[Peca]:
    """Lista todas as peças"""
    return db.query(Peca).offset(skip).limit(limit).all()

def listar_pecas_estoque_baixo(db: Session) -> List[Peca]:
    """Lista peças com estoque baixo"""
    return db.query(Peca).filter(Peca.estoque_atual <= Peca.estoque_minimo).all()

def atualizar_peca(db: Session, id_peca: int, **kwargs) -> Optional[Peca]:
    """Atualiza dados da peça"""
    peca = buscar_peca_por_id(db, id_peca)
    if peca:
        for key, value in kwargs.items():
            if hasattr(peca, key):
                setattr(peca, key, value)
        db.commit()
        db.refresh(peca)
    return peca

def deletar_peca(db: Session, id_peca: int) -> bool:
    """Deleta uma peça"""
    peca = buscar_peca_por_id(db, id_peca)
    if peca:
        db.delete(peca)
        db.commit()
        return True
    return False

# ===================================================
# CRUD - ORDENS DE SERVIÇO
# ===================================================

def criar_ordem_servico(db: Session, id_veiculo: int, id_mecanico: int, numero_os: str = "", observacoes: str = None) -> OrdemServico:
    """Cria uma nova ordem de serviço"""
    os = OrdemServico(numero_os=numero_os, id_veiculo=id_veiculo, id_mecanico=id_mecanico, observacoes=observacoes)
    db.add(os)
    db.commit()
    db.refresh(os)
    return os

def buscar_os_por_id(db: Session, id_os: int) -> Optional[OrdemServico]:
    """Busca OS por ID"""
    return db.query(OrdemServico).filter(OrdemServico.id_os == id_os).first()

def buscar_os_por_numero(db: Session, numero_os: str) -> Optional[OrdemServico]:
    """Busca OS por número"""
    return db.query(OrdemServico).filter(OrdemServico.numero_os == numero_os).first()

def listar_os(db: Session, skip: int = 0, limit: int = 100) -> List[OrdemServico]:
    """Lista todas as OS"""
    return db.query(OrdemServico).offset(skip).limit(limit).all()

def listar_os_por_status(db: Session, status: str) -> List[OrdemServico]:
    """Lista OS por status"""
    return db.query(OrdemServico).filter(OrdemServico.status == status).all()

def atualizar_os(db: Session, id_os: int, **kwargs) -> Optional[OrdemServico]:
    """Atualiza dados da OS"""
    os = buscar_os_por_id(db, id_os)
    if os:
        for key, value in kwargs.items():
            if hasattr(os, key):
                setattr(os, key, value)
        db.commit()
        db.refresh(os)
    return os

def deletar_os(db: Session, id_os: int) -> bool:
    """Deleta uma OS"""
    os = buscar_os_por_id(db, id_os)
    if os:
        db.delete(os)
        db.commit()
        return True
    return False

# ===================================================
# CRUD - ITENS DA OS
# ===================================================

def adicionar_servico_os(db: Session, id_os: int, id_servico: int, quantidade: int = 1) -> ItemOS:
    """Adiciona um serviço à OS"""
    servico = buscar_servico_por_id(db, id_servico)
    if not servico:
        raise ValueError("Serviço não encontrado")
    
    valor_unitario = float(servico.valor)
    subtotal = valor_unitario * quantidade
    
    item = ItemOS(id_os=id_os, id_servico=id_servico, quantidade=quantidade, 
                  valor_unitario=valor_unitario, subtotal=subtotal)
    db.add(item)
    
    # Atualiza valor total da OS
    os = buscar_os_por_id(db, id_os)
    if os:
        os.valor_servicos = float(os.valor_servicos or 0) + subtotal
        os.valor_total = float(os.valor_servicos) + float(os.valor_pecas or 0)
    
    db.commit()
    db.refresh(item)
    return item

def listar_itens_os(db: Session, id_os: int) -> List[ItemOS]:
    """Lista itens de uma OS"""
    return db.query(ItemOS).filter(ItemOS.id_os == id_os).all()

# ===================================================
# CRUD - PEÇAS UTILIZADAS
# ===================================================

def adicionar_peca_os(db: Session, id_os: int, id_peca: int, quantidade: int) -> PecaUtilizada:
    """Adiciona uma peça à OS e atualiza estoque"""
    peca = buscar_peca_por_id(db, id_peca)
    if not peca:
        raise ValueError("Peça não encontrada")
    
    if peca.estoque_atual < quantidade:
        raise ValueError(f"Estoque insuficiente. Disponível: {peca.estoque_atual}")
    
    valor_unitario = float(peca.valor_unitario)
    subtotal = valor_unitario * quantidade
    
    peca_utilizada = PecaUtilizada(id_os=id_os, id_peca=id_peca, quantidade=quantidade,
                                   valor_unitario=valor_unitario, subtotal=subtotal)
    db.add(peca_utilizada)
    
    # Atualiza estoque
    peca.estoque_atual -= quantidade
    
    # Atualiza valor total da OS
    os = buscar_os_por_id(db, id_os)
    if os:
        os.valor_pecas = float(os.valor_pecas or 0) + subtotal
        os.valor_total = float(os.valor_servicos or 0) + float(os.valor_pecas)
    
    db.commit()
    db.refresh(peca_utilizada)
    return peca_utilizada

def listar_pecas_os(db: Session, id_os: int) -> List[PecaUtilizada]:
    """Lista peças utilizadas em uma OS"""
    return db.query(PecaUtilizada).filter(PecaUtilizada.id_os == id_os).all()
