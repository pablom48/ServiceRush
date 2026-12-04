#para empezar importamos todas las constantes y clases que vayamos a usar
from Constantes.Constantes import *
from Clases.Juego import *
from Clases.Chef import *
from Clases.Estacion import *
from Clases.Pedido import*
from Clases.Ingrediente import*
from Clases.Plato import*
import pyxel

#ahora creamos la clase app para que se ejecute el juego
class App:
    def __init__(self):
        pyxel.init(ANCHO, ALTO_TOTAL, title="Service Rush", fps=FPS, display_scale=ESCALA)
        pyxel.load(RUTA_RECURSOS)
        self.__juego = Juego()
        pyxel.run(self.__juego.actualizar, self.__juego.dibujar)
    @property
    def juego(self):
        return self.__juego

if __name__ == "__main__":
    App()