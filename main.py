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
pyxel.run(Juego.update, Juego.draw)