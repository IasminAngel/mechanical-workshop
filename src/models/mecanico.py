"""
Models SQLAlchemy - Mecânico
"""

from sqlalchemy import Column, Integer, String, Numeric, Date
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Mecanico(Base):
    __tablename__ = "mecanicos"
    
    id_mecanico = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    especialidade = Column(String(100))
    telefone = Column(String(15), nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    salario = Column(Numeric(10, 2))
    data_contratacao = Column(Date, default=func.current_date())
    
    # Relacionamentos
    ordens_servico = relationship("OrdemServico", back_populates="mecanico")
    
    def __repr__(self):
        return f"<Mecanico(id={self.id_mecanico}, nome='{self.nome}', especialidade='{self.especialidade}')>"
    
    def to_dict(self):
        return {
            'id_mecanico': self.id_mecanico,
            'nome': self.nome,
            'especialidade': self.especialidade,
            'telefone': self.telefone,
            'cpf': self.cpf,
            'salario': float(self.salario) if self.salario else None,
            'data_contratacao': self.data_contratacao.isoformat() if self.data_contratacao else None
        }
