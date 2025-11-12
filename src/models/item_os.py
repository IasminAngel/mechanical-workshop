"""
Models SQLAlchemy - Item da OS (Serviços)
"""

from sqlalchemy import Column, Integer, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class ItemOS(Base):
    __tablename__ = "itens_os"
    
    id_item = Column(Integer, primary_key=True, autoincrement=True)
    id_os = Column(Integer, ForeignKey('ordens_servico.id_os', ondelete='CASCADE'), nullable=False)
    id_servico = Column(Integer, ForeignKey('servicos.id_servico', ondelete='RESTRICT'), nullable=False)
    quantidade = Column(Integer, default=1)
    valor_unitario = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)
    
    # Relacionamentos
    ordem_servico = relationship("OrdemServico", back_populates="itens")
    servico = relationship("Servico", back_populates="itens_os")
    
    def __repr__(self):
        return f"<ItemOS(id={self.id_item}, id_os={self.id_os}, id_servico={self.id_servico})>"
    
    def to_dict(self):
        return {
            'id_item': self.id_item,
            'id_os': self.id_os,
            'id_servico': self.id_servico,
            'quantidade': self.quantidade,
            'valor_unitario': float(self.valor_unitario) if self.valor_unitario else 0,
            'subtotal': float(self.subtotal) if self.subtotal else 0
        }
