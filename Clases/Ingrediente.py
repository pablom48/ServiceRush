"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
#importamos las constantes para los ingredientes
import pyxel
from Constantes.Constantes import *
#creamos la clase ingredientes
class Ingrediente:
    #en el innit definimos el nombre, el estado (que por default es crudo), y sus coordenadas
    def __init__(self, nombre:str, x:int, y:int):
        #comprobamos que este en la lista
        if nombre not in INGREDIENTES:
            raise ValueError("El ingrediente no es uno de los permitidos")
        self.__nombre = nombre
        self.__estado = "crudo"
        self.__x =x
        self.__y =y

    #definimos el getter del nombre (sin setter porque no se puede cambiar)
    @property
    def nombre(self):
        return self.__nombre
    #creamos el getter y setter de estado para ver si el ingrediente esta cortado, crudo, batido o cocinado
    @property
    def estado(self):
        return self.__estado
    @estado.setter
    def estado(self, estado):
        #checkeamos que sea un string y este en la lista de estados
        if not isinstance(estado, str):
            raise TypeError("El estado no es un string")
        if estado not in ESTADOS:
            raise ValueError("El estado no es uno de los permitidos")
        self.__estado = estado

    def dibujar(self, x, y):
        if (self.__nombre,self.__estado) in SPRITES_INGREDIENTES:

            dibujo = SPRITES_INGREDIENTES[(self.__nombre,self.__estado)]
            u = dibujo[0]
            v = dibujo[1]
            pyxel.blt(x, y, 0, u, v, CASILLA, CASILLA)
