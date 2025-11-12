"""
Models SQLAlchemy - Ordem de Serviço
"""

from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class OrdemServico(Base):
    __tablename__ = "ordens_servico"
    
    id_os = Column(Integer, primary_key=True, autoincrement=True)
    numero_os = Column(String(20), unique=True, nullable=False)
    data_abertura = Column(DateTime, default=func.now())
    data_conclusao = Column(DateTime)
    status = Column(String(20), default='ABERTA')
    id_veiculo = Column(Integer, ForeignKey('veiculos.id_veiculo', ondelete='RESTRICT'), nullable=False)
    id_mecanico = Column(Integer, ForeignKey('mecanicos.id_mecanico', ondelete='RESTRICT'), nullable=False)
    valor_servicos = Column(Numeric(10, 2), default=0)
    valor_pecas = Column(Numeric(10, 2), default=0)
    valor_total = Column(Numeric(10, 2), default=0)
    observacoes = Column(String)
    
    # Relacionamentos
    veiculo = relationship("Veiculo", back_populates="ordens_servico")
    mecanico = relationship("Mecanico", back_populates="ordens_servico")
    itens = relationship("ItemOS", back_populates="ordem_servico", cascade="all, delete-orphan")
    pecas_utilizadas = relationship("PecaUtilizada", back_populates="ordem_servico", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<OrdemServico(id={self.id_os}, numero='{self.numero_os}', status='{self.status}')>"
    
    def to_dict(self):
        return {
            'id_os': self.id_os,
            'numero_os': self.numero_os,
            'data_abertura': self.data_abertura.isoformat() if self.data_abertura else None,
            'data_conclusao': self.data_conclusao.isoformat() if self.data_conclusao else None,
            'status': self.status,
            'id_veiculo': self.id_veiculo,
            'id_mecanico': self.id_mecanico,
            'valor_servicos': float(self.valor_servicos) if self.valor_servicos else 0,
            'valor_pecas': float(self.valor_pecas) if self.valor_pecas else 0,
            'valor_total': float(self.valor_total) if self.valor_total else 0,
            'observacoes': self.observacoes
        }
