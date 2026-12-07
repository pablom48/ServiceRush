#para empezar importamos todas las constantes y clases que vayamos a usar
from Clases.Juego import *
from Constantes.Constantes import *
import pyxel

#ahora creamos la clase app para que se ejecute el juego
class App:
    #en el init inicializamos el pyxel con todas las propiedades pertinentes (sacadas de constantes)
    def __init__(self):
        pyxel.init(ANCHO, ALTO_TOTAL, title="Service Rush", fps=FPS, display_scale=ESCALA)
        pyxel.load(RUTA_RECURSOS)
        #el juego carga la clase juego para que funcione el bucle principal
        self.__juego = Juego()
        pyxel.run(self.__juego.actualizar, self.__juego.dibujar)
    #getter juego
    @property
    def juego(self):
        return self.__juego

if __name__ == "__main__":
    App()