"""
Nombre del archivo: Juego.py
Autor: EYB
Fecha: 23/11/26
Carlos III de Madrid
"""
import pyxel
from Clases.Estacion import Estacion
from Clases.Chef import Chef
from Constantes.Constantes import *
class Juego:

    def __init__(self):
        self.__tablero = []
        self.__chef1 = Chef(1)
        self.__chef2 = Chef(2)

        for fila in range(FILAS_COCINA):
            fila_actual = []
            for col in range(COLUMNAS_COCINA):
                simbolo = MAPA_COCINA[fila][col]
                if simbolo == "SU":
                    fila_actual.append(None)
                else:
                    tipo_estacion = CODIGOS_A_TIPO[simbolo]
                    estacion = Estacion(tipo_estacion, fila, col, simbolo)
                    if simbolo in CODIGOS_A_INGREDIENTE:
                        estacion.ingrediente_fijo = CODIGOS_A_INGREDIENTE[simbolo]
                    fila_actual.append(estacion)
            self.__tablero.append(fila_actual)

    @property
    def tablero(self):
        return self.__tablero

    def actualizar(self):
        self.__chef1.mover()
        self.__chef2.mover()

    def dibujar(self):
        pyxel.cls(0) # para limpiar la pantalla(si no salia el dibujo mal)
        self.__dibujar_tablero_superior()
        self.__dibujar_suelo_cocina()
        self.__dibujar_estaciones()
        self.__chef1.draw()
        self.__chef2.draw()

    def __dibujar_tablero_superior(self):
        suelo_u, suelo_v = SPRITES_ESTACIONES["SU"]
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                x = col * CASILLA
                y = ALTO_TABLERO + fila * CASILLA
                pyxel.blt(x, y,0, suelo_u, suelo_v, CASILLA, CASILLA)

    def __dibujar_estaciones(self):
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                estacion = self.__tablero[fila][col]
                if estacion is not None:
                    estacion.dibujar(ALTO_TABLERO)

    def __dibujar_suelo_cocina(self):
        suelo_u, suelo_v = SPRITES_ESTACIONES["SU"]
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                x = col * CASILLA
                y = ALTO_TABLERO + fila * CASILLA
                pyxel.blt(x, y, 0, suelo_u, suelo_v, CASILLA, CASILLA)
