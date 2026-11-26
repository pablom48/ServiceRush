"""
 from Constantes.Constantes import *
from Clases.Juego import *
from Clases.Chef import *
from Clases.Estacion import *
from Clases.Pedido import*
from Clases.Ingrediente import*
from Clases.Plato import*
import pyxel

pyxel.init(ANCHO, ALTO_TOTAL, title="Service Rush", fps=FPS, display_scale=ESCALA_PANTALLA)
pyxel.load("Pyxel/SR.pyxres")
Juego = Juego()
pyxel.run(Juego.update, Juego.draw) """

"""Punto de entrada de Service Rush."""
from pathlib import Path
import pyxel
from Constantes.Constantes import *
from Clases.Juego import Juego


class App:
    """Inicializa Pyxel, carga recursos y ejecuta el bucle principal."""

    def __init__(self):
        pyxel.init(
            ANCHO,
            ALTO_TOTAL,
            title="Service Rush",
            fps=FPS,
            display_scale=ESCALA,
        )
        self.__cargar_paleta()
        pyxel.load(RUTA_RECURSOS)
        self.__juego = Juego()
        pyxel.run(self.__update, self.__draw)

    def __cargar_paleta(self):
        ruta = Path(RUTA_PALETA)
        if not ruta.exists():
            return

        colores = []
        archivo = open(ruta, "r", encoding="utf-8")
        for linea in archivo:
            limpia = linea.strip()
            if limpia and not limpia.startswith("#"):
                hex_limpio = limpia.lstrip("#")
                color_num = int(hex_limpio, 16)
                colores.append(color_num)
        archivo.close()

        if len(colores) == 16:
            pyxel.colors.from_list(colores)

    def __update(self):
        self.__juego.actualizar()

    def __draw(self):
        self.__juego.dibujar()


if __name__ == "__main__":
    App()