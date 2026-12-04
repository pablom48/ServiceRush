"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
#Crear clases para los objetos del proyecto final. Para cada clase crear el metodo init y las
#propiedades y setters necesarios.

"""Para crear a los chefs he creado las siguientes atributos: primero el identificador para poder
saber en todo momento si es el chef 1 o 2, luego la posición en x e y por separado, que empiezan cada 
uno en su casilla in inicial, tambien su dirección que comienza siendo para ambos el centro del 
tablero, y objeto_mano que nos dice lo que indica"""
import pyxel
from Constantes.Constantes import *
from Clases.Plato import Plato
class Chef:
    def __init__(self, identificador:int):
        if identificador not in (1, 2):
            raise ValueError('El identificador debe ser 1 o 2')
        self.__id = identificador
        #en el juego de verdad los numeros tienen que ser constantes fijas de un archivo de constantes
        if identificador == 1:
            col_ini, fila_ini = POS_INICIAL_01
            direccion = [0,1]
        else:
            col_ini, fila_ini = POS_INICIAL_02
            direccion = [0, -1]
        self.__x = col_ini * CASILLA
        self.__y = ALTO_TABLERO + (fila_ini * CASILLA)
        self.__direccion = direccion
        self.__objeto_mano = None
        #self.__teclas = dict[str, int]()

    #getter del identificador (sin setter porque no se cambia)
    @property
    def id(self):
        return self.__id


    #setter y getter del vector de dirección
    @property
    def direccion(self):
        return self.__direccion
    @direccion.setter
    def direccion(self, direccion):
        if not isinstance(direccion, list):
            raise TypeError('El direccion debe ser una lista')
        self.__direccion = direccion

    #setter y getter del objet_mano
    @property
    def objeto_mano(self):
        return self.__objeto_mano
    @objeto_mano.setter
    def objeto_mano(self, objeto_mano):
        if objeto_mano is not None and not isinstance(objeto_mano, Plato):
            raise TypeError('El objeto en la mano debe ser un string')
        self.__objeto_mano = objeto_mano

    #x e y solo tienen getter porque se cambian mediante mover
    @property
    def x(self):
        return self.__x
    @property
    def y(self):
        return self.__y

        # metodo casilla_frontal para saber que tiene delante el chef
    @property
    def casilla_frontal(self):
        columna_actual = (self.__x + CASILLA //2) // CASILLA
        fila_actual = (self.__y + CASILLA//2) // CASILLA
        fila_frente = fila_actual + self.__direccion[1]
        col_frente = columna_actual + self.__direccion[0]
        return (fila_frente, col_frente)

    #creamos la accion de movimiento de los chefs
    def mover(self):
        dx, dy = 0, 0
        #elegimos las teclas en función del cheff que sea
        if self.__id ==1:
            if pyxel.btn(pyxel.KEY_W): dy = -1
            elif pyxel.btn(pyxel.KEY_S): dy = 1
            elif pyxel.btn(pyxel.KEY_A): dx = -1
            elif pyxel.btn(pyxel.KEY_D):dx = 1
        else:
            if pyxel.btn(pyxel.KEY_UP):  dy = -1
            elif pyxel.btn(pyxel.KEY_DOWN): dy = 1
            elif pyxel.btn(pyxel.KEY_LEFT): dx = -1
            elif pyxel.btn(pyxel.KEY_RIGHT): dx = 1
        #ahora establecemos los limites del tablero, si se va a salir no se mueve
        if self.__id ==1:
            if (dx != 0 or dy != 0):
                self.__direccion = [dx, dy]
                nueva_x = self.__x + dx * VELOCIDAD
                nueva_y = self.__y + dy * VELOCIDAD
                #para que no parezca que la hitbox del chef es mayor que su dibujo en los bordes le damos 4 pixeles de concesion
                if (0-4)<= nueva_x <= (LIMITE_LATERAL + 4):
                    self.__x = nueva_x
                if LIMITE_INFERIOR_UNO <= nueva_y <= LIMITE_SUPERIOR_UNO:
                    self.__y = nueva_y
        else:
            if (dx != 0 or dy != 0):
                self.__direccion = [dx, dy]
                nueva_x = self.__x + dx * VELOCIDAD
                nueva_y = self.__y + dy * VELOCIDAD
                if (0-4)<= nueva_x <= (LIMITE_LATERAL + 4):
                    self.__x = nueva_x
                if LIMITE_INFERIOR_DOS <= nueva_y <= LIMITE_SUPERIOR_DOS:
                    self.__y = nueva_y

    #creamos ahora un metodo para que el chef sepa si el jugador quiere actuar
    def quiere_actuar(self):
        if self.__id == 1:
            return pyxel.btnp(pyxel.KEY_LSHIFT)
        else:
            return pyxel.btnp(pyxel.KEY_RSHIFT)

    #creamos el metodo para dibujar a los cheffs en la casilla que se encuentren
    def draw(self):
        #elegimos el dibujo en funcion de la direccion
        if self.__direccion == [0, 1]:
            orientacion = "frente"
        elif self.__direccion == [0, -1]:
            orientacion = "espalda"
        elif self.__direccion == [1, 0]:
            orientacion = "derecha"
        elif self.__direccion == [-1, 0]:
            orientacion = "izquierda"
        #y tambien en funcion de si llevan plato o no
        tipo = (self.__id, orientacion)
        if self.__objeto_mano is None:
            u, v = SPRITES_CHEFS[tipo]
        else:
            u, v = SPRITES_CHEFS_PLATO[tipo]
        #por ultimo los dibujamos en su posicion
        pyxel.blt(self.__x, self.__y, 0, u, v, CASILLA, CASILLA, 0)