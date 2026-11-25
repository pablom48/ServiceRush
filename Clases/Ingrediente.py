"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
from Constantes import INGREDIENTES, ESTADOS
class Ingrediente:
    def __init__(self, nombre:str, x:int, y:int):
        if nombre not in INGREDIENTES:
            raise ValueError("El ingrediente no es uno de los permitidos")
        self.__nombre = nombre
        self.__estado = "crudo"
        self.__x =x
        self.__y =y
    @property
    def nombre(self):
        return self.__nombre

    @property
    def estado(self):
        return self.__estado
    @estado.setter
    def estado(self, estado):
        if not isinstance(estado, str):
            raise TypeError("El estado no es un string")
        if estado not in ESTADOS:
            raise ValueError("El estado no es uno de los permitidos")
        self.__estado = estado
