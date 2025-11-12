"""
Models SQLAlchemy - Veículo
"""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Veiculo(Base):
    __tablename__ = "veiculos"
    
    id_veiculo = Column(Integer, primary_key=True, autoincrement=True)
    placa = Column(String(7), unique=True, nullable=False)
    modelo = Column(String(50), nullable=False)
    marca = Column(String(50), nullable=False)
    ano = Column(Integer, nullable=False)
    cor = Column(String(20))
    id_cliente = Column(Integer, ForeignKey('clientes.id_cliente', ondelete='CASCADE'), nullable=False)
    data_cadastro = Column(DateTime, default=func.now())
    
    # Relacionamentos
    cliente = relationship("Cliente", back_populates="veiculos")
    ordens_servico = relationship("OrdemServico", back_populates="veiculo")
    
    def __repr__(self):
        return f"<Veiculo(id={self.id_veiculo}, placa='{self.placa}', modelo='{self.modelo}')>"
    
    def to_dict(self):
        return {
            'id_veiculo': self.id_veiculo,
            'placa': self.placa,
            'modelo': self.modelo,
            'marca': self.marca,
            'ano': self.ano,
            'cor': self.cor,
            'id_cliente': self.id_cliente,
            'data_cadastro': self.data_cadastro.isoformat() if self.data_cadastro else None
        }
