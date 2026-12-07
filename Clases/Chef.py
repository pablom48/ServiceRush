"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
#primero para la clase chef llamamos a todas las constantes y atributos necesarios
import pyxel
from Constantes.Constantes import *
from Clases.Plato import Plato
#creamos la clase con los atributos en el init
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
        self.__plato_mano = None
        self.__ingrediente_mano = None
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
    def plato_mano(self):
        return self.__plato_mano
    @plato_mano.setter
    def plato_mano(self, plato_mano):
        if plato_mano is not None and not isinstance(plato_mano, Plato):
            raise TypeError('El objeto en la mano debe ser un Plato')
        self.__plato_mano = plato_mano

    @property
    def ingrediente_mano(self):
        return self.__ingrediente_mano

    @ingrediente_mano.setter
    def ingrediente_mano(self, nuevo_ingrediente):
        self.__ingrediente_mano = nuevo_ingrediente

    def lleva_plato(self):
        return self.__plato_mano is not None

    def lleva_ingrediente(self):
        return self.__ingrediente_mano is not None

    def manos_libres(self):
        return self.__plato_mano is None and self.__ingrediente_mano is None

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
        fila_actual = (self.__y - ALTO_TABLERO + CASILLA // 2) // CASILLA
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
        if self.__plato_mano is None and self.__ingrediente_mano is None:
            u, v = SPRITES_CHEFS[tipo]
        else:
            u, v = SPRITES_CHEFS_PLATO[tipo]
        #por ultimo los dibujamos en su posicion
        pyxel.blt(self.__x, self.__y, 0, u, v, CASILLA, CASILLA, 0)