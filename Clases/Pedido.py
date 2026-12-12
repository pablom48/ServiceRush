"""
Nombre del archivo: Pedido.py
Autor: EYB
Fecha: 26/11/26
Carlos III de Madrid
"""
import pyxel

from Clases.Plato import Plato
from Constantes.Constantes import *
class Pedido:
    #representa un pedido que deben crear entre los 2 chefs, con sus características y requisitos incluyendo: los ingredientes, puntos, tiempo y estado

    def __init__(self, nombre_receta:str):
        if not isinstance(nombre_receta, (str)):
            raise TypeError("El nombre debe ser un string")
        if nombre_receta not in RECETAS:
            raise ValueError("la receta no esta aceptada")
        self.__receta = nombre_receta
        self.__ingredientes = (RECETAS[nombre_receta]["ingredientes"])
        self.__puntos = (RECETAS[nombre_receta]["puntos"])
        self.__penalizacion = (RECETAS[nombre_receta]["penalizacion"])
        self.__tiempo_maximo = (RECETAS[nombre_receta]["tiempo"]*FPS)
        self.__tiempo_restante = (RECETAS[nombre_receta]["tiempo"]*FPS)
        self.__estado = "activo"

    #getters de la receta, puntos y tiempo (sin setter porque no pueden cambiar)
    @property
    def receta(self):
        return self.__receta
    @property
    def ingredientes(self):
        return self.__ingredientes
    @property
    def puntos(self):
        return self.__puntos
    @property
    def penalizacion(self):
        return self.__penalizacion
    @property
    def tiempo_maximo(self):
        return self.__tiempo_maximo

    #getter y setter del tiempo restante, validando que no sea negativo
    @property
    def tiempo_restante(self):
        return self.__tiempo_restante
    @tiempo_restante.setter
    def tiempo_restante(self, tiempo_restante):
        if not isinstance(tiempo_restante, (int)):
            raise TypeError("El tiempo debe ser un integer")
        if tiempo_restante < 0:
            raise ValueError("El tiempo debe ser mayor o igual a cero")
        self.__tiempo_restante = tiempo_restante

    #getter y setter del estado del pedido
    @property
    def estado(self):
        return self.__estado
    @estado.setter
    def estado(self, estado):
        if not isinstance(estado, (str)):
            raise TypeError("El estado debe ser un string")
        if estado not in ESTADOS_PEDIDO:
            raise ValueError("El estado no es valido")
        self.__estado = estado

    #va reduciendo el tiempo que queda para completar el pedido, y si no da tiempo lo marca como caducado
    def actualizar_tiempo(self):
        if self.__estado == "activo":
            self.__tiempo_restante -= 1
            if self.__tiempo_restante <= 0:
                self.__estado = "caducado"

    #marca el pedido como completado, cambia su estado
    def marcar_completado(self):
        if self.__estado == "activo":
            self.__estado = "completado"

    #comprueba si el plato entregado coincide con la receta del pedido
    def coincide_con_plato(self, plato_entregado):
        if isinstance(plato_entregado, Plato):
            if plato_entregado.tiene_receta() == True:
                if plato_entregado.nombre == self.__receta:
                    return True
        return False

    #dibuja el pedido en la parte superior, con su imagen y la imagen de los ingredientes necesarios, y el tiempo máximo
    def dibujar(self,x,y):
        #dibujamos las comandas en forma de postit amarillo, con los rectangulos, la receta y sus ingredientes
        pyxel.rect(x,y,TAMANO_COMANDA_X,TAMANO_COMANDA_Y, 37)
        (u,v) = SPRITES_PLATO[self.__receta]
        pyxel.rect(x,y,TAMANO_COMANDA_X,3, 35)
        pyxel.rect(x+18,y + 4,TAMANO_COMANDA_X -20,CASILLA +2 , 8)
        pyxel.blt(x+1, y+1,0, u, v, CASILLA,CASILLA,0)
        desp = 18
        for i in self.__ingredientes:
            (u,v) = SPRITES_INGREDIENTES[i]
            pyxel.blt(x + desp, y + 4, 0, u, v, CASILLA, CASILLA, 0)
            desp +=7
        #además, añadimos una barra de tiempo para saber cuanto queda, que cambia de color para avisar
        ancho_barra = int(40 * self.__tiempo_restante / self.__tiempo_maximo)
        if self.__tiempo_restante >= (self.__tiempo_maximo*2)/3:
            color = 40
        elif self.__tiempo_maximo/3 <= self.__tiempo_restante <= self.__tiempo_maximo*2/3:
            color = 32
        elif self.__tiempo_restante <= self.__tiempo_maximo/3:
            color = 16
        pyxel.rect(x + 2, y + 24, ancho_barra, 2, color)

