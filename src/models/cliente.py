"""
Models SQLAlchemy - Cliente
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Cliente(Base):
    __tablename__ = "clientes"
    
    id_cliente = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    telefone = Column(String(15), nullable=False)
    email = Column(String(100))
    endereco = Column(String)
    data_cadastro = Column(DateTime, default=func.now())
    
    # Relacionamentos
    veiculos = relationship("Veiculo", back_populates="cliente", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Cliente(id={self.id_cliente}, nome='{self.nome}', cpf='{self.cpf}')>"
    
    def to_dict(self):
        return {
            'id_cliente': self.id_cliente,
            'nome': self.nome,
            'cpf': self.cpf,
            'telefone': self.telefone,
            'email': self.email,
            'endereco': self.endereco,
            'data_cadastro': self.data_cadastro.isoformat() if self.data_cadastro else None
        }
