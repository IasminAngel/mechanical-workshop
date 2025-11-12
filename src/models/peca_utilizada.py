"""
Models SQLAlchemy - Peças Utilizadas
"""

from sqlalchemy import Column, Integer, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class PecaUtilizada(Base):
    __tablename__ = "pecas_utilizadas"
    
    id_peca_utilizada = Column(Integer, primary_key=True, autoincrement=True)
    id_os = Column(Integer, ForeignKey('ordens_servico.id_os', ondelete='CASCADE'), nullable=False)
    id_peca = Column(Integer, ForeignKey('pecas.id_peca', ondelete='RESTRICT'), nullable=False)
    quantidade = Column(Integer, nullable=False)
    valor_unitario = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)
    
    # Relacionamentos
    ordem_servico = relationship("OrdemServico", back_populates="pecas_utilizadas")
    peca = relationship("Peca", back_populates="pecas_utilizadas")
    
    def __repr__(self):
        return f"<PecaUtilizada(id={self.id_peca_utilizada}, id_os={self.id_os}, id_peca={self.id_peca})>"
    
    def to_dict(self):
        return {
            'id_peca_utilizada': self.id_peca_utilizada,
            'id_os': self.id_os,
            'id_peca': self.id_peca,
            'quantidade': self.quantidade,
            'valor_unitario': float(self.valor_unitario) if self.valor_unitario else 0,
            'subtotal': float(self.subtotal) if self.subtotal else 0
        }
