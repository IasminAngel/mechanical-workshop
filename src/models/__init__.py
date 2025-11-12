"""
Models - Exportação de todos os modelos
"""

from .cliente import Cliente
from .veiculo import Veiculo
from .mecanico import Mecanico
from .servico import Servico
from .peca import Peca
from .ordem_servico import OrdemServico
from .item_os import ItemOS
from .peca_utilizada import PecaUtilizada

__all__ = [
    'Cliente',
    'Veiculo',
    'Mecanico',
    'Servico',
    'Peca',
    'OrdemServico',
    'ItemOS',
    'PecaUtilizada'
]
