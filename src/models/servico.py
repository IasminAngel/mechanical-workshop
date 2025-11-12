"""
Models SQLAlchemy - Serviço
"""

from sqlalchemy import Column, Integer, String, Numeric
from sqlalchemy.orm import relationship
from ..database import Base

class Servico(Base):
    __tablename__ = "servicos"
    
    id_servico = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(200), nullable=False)
    valor = Column(Numeric(10, 2), nullable=False)
    tempo_estimado = Column(Integer)  # em minutos
    categoria = Column(String(50))
    
    # Relacionamentos
    itens_os = relationship("ItemOS", back_populates="servico")
    
    def __repr__(self):
        return f"<Servico(id={self.id_servico}, descricao='{self.descricao}', valor={self.valor})>"
    
    def to_dict(self):
        return {
            'id_servico': self.id_servico,
            'descricao': self.descricao,
            'valor': float(self.valor) if self.valor else 0,
            'tempo_estimado': self.tempo_estimado,
            'categoria': self.categoria
        }
