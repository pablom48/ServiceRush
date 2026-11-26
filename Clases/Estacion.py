"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
#hay que ponerlos en constantes.py
#ESTACIONES = ["Cajon", "Tabla", "Batidora", "Sarten", "Pila",
              #"Entrega", "Basura", "Encimera", "Pared", "Paso"]
#INGREDIENTES_FIJOS = ["cebolla", "huevo", "chorizo", "tomate", "patata"]
#plato es un objeto que hay que importar cuando este hecho
import pyxel
from Clases.Plato import Plato
from Constantes.Constantes import *
class Estacion:
    def __init__(self, tipo:str, fila:int, columna:int, codigo:str):
        if not isinstance(fila, int) or not isinstance(columna, int):
            raise TypeError("La fila y la columna deben de ser enteros")
        if tipo not in ESTACIONES:
            raise ValueError("Tipo de estación no aceptado")
        self.__tipo = tipo
        self.__fila = fila
        self.__columna = columna
        self.__ingrediente_fijo = None
        self.__contenido = None
        self.__tiempo_preparacion = None
        if codigo is None:
            self.__codigo = tipo
        else:
            self.__codigo = codigo

    #getter y setter para el tipo de estación
    @property
    def tipo(self):
        return self.__tipo
    @tipo.setter
    def tipo(self, tipo):
        if tipo not in ESTACIONES:
            raise ValueError("Tipo no aceptado")
        self.__tipo = tipo

    #Getter y setter de la fila y columna en la que está la estación.
    #Tupla con la x/y inicial y la final
    @property
    def fila(self) -> int:
        return self.__fila
    @property
    def columna(self) -> int:
        return self.__columna

    #definimos un metodo que asigna un ingrediente fijo a la estación si esta es un cajón
    @property
    def ingrediente_fijo(self):
        if self.tipo == "Cajon":
            return self.__ingrediente_fijo
        else:
            return None
    @ingrediente_fijo.setter
    def ingrediente_fijo(self, ingrediente_fijo):
        if self.__tipo != "Cajon" and ingrediente_fijo is not None:
            raise ValueError("Solo los cajones pueden tener un ingrediente fijo")
        if ingrediente_fijo not in INGREDIENTES_FIJOS:
            if ingrediente_fijo is not None:
                raise ValueError("ingrediente no aceptado")
        if ingrediente_fijo is not None and not isinstance(ingrediente_fijo, str):
            raise TypeError("El ingrediente del cajon debe ser un string o None")
        self.__ingrediente_fijo = ingrediente_fijo

    #definimos un metodo para asignar un elemento en una casilla si esta puede tener elementos encima
    @property
    def contenido(self):
        if self.tipo in ("Cajon", "Basura", "Entrega", "Pila", "Pared"):
            return None
        return self.__contenido
    @contenido.setter
    def contenido(self, nuevo_contenido):
        #si es uno de estas estaciones no se puede poner nada encima
        if self.__tipo in ("Cajon", "Basura", "Entrega", "Pila", "Pared"):
            raise ValueError(f"La estación {self.__tipo} no puede almacenar objetos")
        #cualquier estacion se puede vaciar
        if nuevo_contenido is None:
            self.__contenido = None
            return
        #Encimeras y superficies de paso solo aceptan un objeto Plato
        if self.__tipo in ("Encimera", "Paso"):
            if not isinstance(nuevo_contenido, Plato):
                raise TypeError("En encimeras y pasos solo se pueden dejar platos")
        #Tablas y aparatos aceptan una lista de Ingredientes (o un str con la receta lista)
        elif self.__tipo in ("Tabla", "Batidora", "Sarten"):
            if not isinstance(nuevo_contenido, (list, str)):
                raise TypeError("En tablas y aparatos solo van listas de ingredientes o recetas")
        self.__contenido = nuevo_contenido

    #definimos un metodo que asigne un tiempo de cocion a las estaciones que lo necesiten
    @property
    def tiempo_preparacion(self):
        if self.tipo == "Batidora" or self.tipo == "Sarten":
            return self.__tiempo_preparacion
        else:
            return None
    @tiempo_preparacion.setter
    def tiempo_preparacion(self, tiempo_preparacion):
        if tiempo_preparacion is not None and not isinstance(tiempo_preparacion, int):
            raise TypeError("El tiempo del preparacion debe ser un numero de segundos o None")
        if tiempo_preparacion is not None and tiempo_preparacion < 0 :
            raise ValueError("el tiempo de preparacion debe ser mayor que 0")
        self.__tiempo_preparacion = tiempo_preparacion

    def dibujar(self, alto_tablero=0):
        clave = self.__codigo if self.__codigo in SPRITES_ESTACIONES else self.__tipo
        u, v = SPRITES_ESTACIONES[clave]
        x = self.__columna * CASILLA
        y = alto_tablero + self.__fila * CASILLA
        pyxel.blt(x, y, 0, u, v, CASILLA, CASILLA)

    #falta: metodo interactuar
    #falta: metodo draw