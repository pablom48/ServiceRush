"""
Nombre del archivo: Pedido.py
Autor: EYB
Fecha: 26/11/26
Carlos III de Madrid
"""
from Plato import Plato
class Pedido(Plato):
class Pedido:

    def __init__(self, plato:Plato):
        """Inicializa el pedido asociado a un plato, tiempo y puntuación."""
        self.__plato = plato
        self.__tiempo_restante = 60
        self.__tiempo_maximo = 60
        self.__puntos = 100
        self.__estado = "activo"
