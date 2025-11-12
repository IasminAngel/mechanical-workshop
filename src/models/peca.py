"""
Models SQLAlchemy - Peça
"""

from sqlalchemy import Column, Integer, String, Numeric, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Peca(Base):
    __tablename__ = "pecas"
    
    id_peca = Column(Integer, primary_key=True, autoincrement=True)
    codigo = Column(String(50), unique=True, nullable=False)
    descricao = Column(String(200), nullable=False)
    marca = Column(String(50))
    valor_unitario = Column(Numeric(10, 2), nullable=False)
    estoque_atual = Column(Integer, nullable=False, default=0)
    estoque_minimo = Column(Integer, default=5)
    data_cadastro = Column(DateTime, default=func.now())
    
    # Relacionamentos
    pecas_utilizadas = relationship("PecaUtilizada", back_populates="peca")
    
    def __repr__(self):
        return f"<Peca(id={self.id_peca}, codigo='{self.codigo}', descricao='{self.descricao}')>"
    
    def to_dict(self):
        return {
            'id_peca': self.id_peca,
            'codigo': self.codigo,
            'descricao': self.descricao,
            'marca': self.marca,
            'valor_unitario': float(self.valor_unitario) if self.valor_unitario else 0,
            'estoque_atual': self.estoque_atual,
            'estoque_minimo': self.estoque_minimo,
            'data_cadastro': self.data_cadastro.isoformat() if self.data_cadastro else None
        }
