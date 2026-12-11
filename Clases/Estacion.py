"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
import pyxel
from Clases.Plato import Plato
from Clases.Ingrediente import *
from Constantes.Constantes import *
class Estacion:
    """Va  a ser: un cajón, una tabla, un aparato o una encimera"""

    def __init__(self, tipo:str, fila:int, columna:int, codigo:str):
        #validamos que los tipos estén dentro de los permitidos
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

    #getter y setter de la fila y columna en la que está la estación.
    @property
    def fila(self) -> int:
        return self.__fila
    @property
    def columna(self) -> int:
        return self.__columna

    #definimos un metodo que asigna un ingrediente fijo a la estación si esta es un cajón
    #getter y setter del ingrediente fijo
    @property
    def ingrediente_fijo(self):
        if self.tipo == "Cajon":
            return self.__ingrediente_fijo
        else:
            return None
    @ingrediente_fijo.setter
    def ingrediente_fijo(self, ingrediente_fijo):
        if self.__tipo != "Cajon":
            raise ValueError("Solo los cajones pueden tener un ingrediente fijo")
        if ingrediente_fijo is not None:
            if not isinstance(ingrediente_fijo, str):
                raise TypeError("El ingrediente del cajon debe ser un string o None")
            if ingrediente_fijo not in INGREDIENTES:
                raise ValueError("ingrediente no aceptado")
        self.__ingrediente_fijo = ingrediente_fijo

    #definimos un metodo para asignar un elemento en una casilla si esta puede tener elementos encima
    #getter y setter del contenido en la estación
    @property
    def contenido(self):
        return self.__contenido
    @contenido.setter
    def contenido(self, nuevo_contenido):
        #sacamos error valueerror si no es un cajon
        if self.__tipo in ("Cajon", "Basura", "Entrega", "Pila", "Pared"):
            raise ValueError(f"La estación {self.__tipo} no puede almacenar objetos")
        #permitimos que cualquier estacion se pueda vaciar
        if nuevo_contenido is None:
            self.__contenido = None
        #hacemos que las  encimeras y superficies de paso solo aceptan un objeto plato
        elif self.__tipo in ("Encimera", "Paso"):
            if not isinstance(nuevo_contenido, (Plato)):
                raise TypeError("En encimeras y pasos solo se pueden dejar platos")
            else:
                self.__contenido = nuevo_contenido
        #las tablas y aparatos aceptan una lista de ingredientes
        elif self.__tipo in ("Tabla", "Batidora", "Sarten"):
            if not isinstance(nuevo_contenido, (list, str)):
                raise TypeError("En tablas y aparatos solo van listas de ingredientes o recetas")
            else:
                self.__contenido = nuevo_contenido

    #ahora creamos un metodo para saber si la estacion tiene contenido (un plato)
    def esta_libre(self):
        return self.__contenido is None
    #y otro metodo con el que ponemos el plato encima de las estaciones
    def poner_contenido(self, objeto):
        if objeto is None:
            raise ValueError("El contenido no puede estar vacío")
        #si es la basura, simplemente nos cargamos el contenido
        if self.__tipo == "Basura":
            self.__contenido = None
            return True
        #si no, comprobamos que no haya contenido y luego lo pone o no
        if self.__contenido is not None:
            return False
        #aqui no puede estar el atributo en privado porque daba error (no pasaba por el setter)
        self.contenido = objeto
        return True
    #también tenemos que crear el metodo para coger el contenido de una estación
    def retirar_contenido(self):
        objeto = self.__contenido
        self.__contenido = None
        return objeto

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

    #el metodo con el que dibujamos todas las estaciones, en funcion del codigo que hemos asignado a cada
    def dibujar(self, alto_tablero=0):
        if self.__codigo in SPRITES_ESTACIONES:
            clave = self.__codigo
        else:
            clave = self.__tipo

        dibujo = SPRITES_ESTACIONES[clave]
        u = dibujo[0]
        v = dibujo[1]
        x = self.__columna * CASILLA
        y_cocina = self.__fila * CASILLA
        y = y_cocina + alto_tablero
        pyxel.blt(x, y, 0, u, v, CASILLA, CASILLA)
        if self.__contenido is not None:
            if isinstance(self.__contenido, Plato):
                self.__contenido.dibujar(x, y)
            if isinstance(self.__contenido, str):
                if self.__contenido in SPRITES_RECETAS:
                    receta = SPRITES_RECETAS[self.__contenido]
                    u = receta[0]
                    v = receta[1]
                    pyxel.blt(x, y,0, u, v, CASILLA, CASILLA, 0)
            if isinstance(self.__contenido, list):
                i = 0
                for elemento in self.__contenido:
                    (dx, dy) = ROTACIONES_INGREDIENTES[i % NUMERO_DE_ROTACIONES]
                    elemento.dibujar(x +dx, y+dy)
                    i +=1


