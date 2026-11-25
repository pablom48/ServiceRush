"""
Nombre del archivo: Juego.py
Autor: EYB
Fecha: 23/11/26
Carlos III de Madrid
"""
import pyxel
from Estacion import Estacion
from Chef import Chef
from Constantes import (ANCHOpantalla, ALTOpantalla, FILASCOCINA, COLUMNASCOCINA, CELDA, pantalla, SUELO_BANCO, SUELO_U, SUELO_V)
class Juego:

    def __init__(self):
        self.__tablero = []
        self.__chef1 = 0
        self.__chef2 = 0

        for fila in range(FILASCOCINA):
            filaActual = []
            for col in range(COLUMNASCOCINA):
                simbolo = pantalla[fila][col]
                if simbolo == " ":
                    filaActual.append(None)
                else:
                    estacion = Estacion(simbolo, fila, col)
                    filaActual.append(estacion)
            self.__tablero.append(filaActual)

    def dibujar(self):
        pyxel.cls(0) # para limpiar la pantalla(si no salia el dibujo mal)
        self.__dibujar_tablero_superior()
        self.__dibujar_suelo_cocina()
        self.__dibujar_estaciones()
        self.__chef1.dibujar()
        self.__chef2.dibujar()

    def __dibujar_tablero_superior(self):
        for fila in range(FILASCOCINA):
            for col in range(COLUMNASCOCINA):
                x = col * CELDA
                y = ALTOpantalla + fila * CELDA
                pyxel.blt(x, y, SUELO_BANCO, SUELO_U, SUELO_V, CELDA, CELDA)

    def __dibujar_estaciones(self):
        for fila in range(FILASCOCINA):
            for col in range(COLUMNASCOCINA):
                estacion = self.__tablero[fila][col]
                if estacion is not None:
                    estacion.dibujar(ALTOpantalla)
