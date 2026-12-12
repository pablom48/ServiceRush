"""
Nombre del archivo: Plato.py
Autor: EYB
Fecha: 26/11/26
Carlos III de Madrid
"""
#importamos los archivos que necesitamos
import pyxel

from Clases.Ingrediente import *
from Constantes.Constantes import *
#creamos la clase plato, con un nombre que va a estar vacio de primeras
# e "ingredientes" que va a ser el contenido
class Plato:
    """Representa un plato que primero está vacío, puede acumular ingredientes y formar una receta"""

    def __init__(self):
        self.__nombre = "vacio"
        self.__ingredientes = []

    #getter y setter del nombre, para que solo pueda ser un string
    @property
    def nombre(self):
        return self.__nombre
    @nombre.setter
    def nombre(self, nuevo_nombre):
        if not isinstance(nuevo_nombre, str):
            raise TypeError("El nombre del plato debe ser un string")
        if nuevo_nombre.strip() == "":
            raise ValueError("El nombre del plato no puede estar vacío")
        self.__nombre = nuevo_nombre

    #getter y setter de ingredientes, que tienen que ser una lista de su contenido (puede ser solo uno)
    @property
    def ingredientes(self):
        return self.__ingredientes
    @ingredientes.setter
    def ingredientes(self, lista):
        if not isinstance(lista, list):
            raise TypeError("Los ingredientes deben ser una lista")
        self.__ingredientes = list(lista)

    #creamos un metodo para saber si el plato esta vacío o no
    def esta_vacio(self):
        if self.__nombre == "vacio" and self.__ingredientes == []:
            return True
        else:
            return False
    #creamos un metodo para saber si el plato tiene una receta ya terminada o no
    def tiene_receta(self):
        if self.__nombre in RECETAS:
            return True
        else:
            return False
    #creamos un metodo para que añada los ingredientes al plato
    def agregar_ingrediente(self, ingrediente):
        if isinstance(ingrediente, Ingrediente):
            self.__ingredientes.append(ingrediente)
        else:
            raise TypeError ("no es un ingrediente")

    #vacía el plato sin ingredientes.
    def vaciar(self):
        self.__ingredientes = []
        self.__nombre = "vacio"

    #si cumple los requisitos de la receta devuelve el nombre de la receta
    def comprobar_receta(self,aparato):
        actuales =[]
        for objeto in self.__ingredientes:
            actuales.append((objeto.nombre, objeto.estado))
        #comprobamos que la receta cuadre con la de los libros, para eso ordenamos ambas listas con sorted
        for nombre in RECETAS:
            if aparato == RECETAS[nombre]["aparato"]:
                if sorted(actuales) == sorted(RECETAS[nombre]["ingredientes"]):
                    return nombre
        return None

    #dibuja el plato tal como esté: completado o estropeado, o con los ingredientes
    def dibujar(self,x , y):
        if self.__nombre in RECETAS or self.__nombre == "estropeado":
            u = SPRITES_PLATO[self.__nombre][0]
            v = SPRITES_PLATO[self.__nombre][1]
            pyxel.blt(x, y, 0, u, v, CASILLA, CASILLA, 0)
        elif self.__nombre == "vacio":
            if isinstance(self.__ingredientes, list):
                u = SPRITES_PLATO["vacio"][0]
                v = SPRITES_PLATO["vacio"][1]
                pyxel.blt(x, y, 0, u, v, CASILLA, CASILLA, 0)

                #establecemos un desplazamiento a la hora de dibujar los ingredientes en el plato, ya que sino no se distinguen ya que se solaparian.
                i = 0
                for ing in self.__ingredientes:
                    (dx, dy) = ROTACIONES_INGREDIENTES[i % NUMERO_DE_ROTACIONES]
                    ing.dibujar(x +dx, y+dy)
                    i+=1

