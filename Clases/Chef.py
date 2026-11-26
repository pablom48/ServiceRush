"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
#Crear clases para los objetos del proyecto final. Para cada clase crear el metodo init y las
#propiedades y setters necesarios.

"""Para crear a los chefs he creado las siguientes atributos: primero el identificador para poder
saber en todo momento si es el chef 1 o 2, luego la posición en x e y por separado, que empiezan cada 
uno en su casilla in inicial, tambien su dirección que comienza siendo para ambos el centro del 
tablero, y objeto_mano que nos dice lo que indica"""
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
            direccion = [0, 1]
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
        #cuando esté la clase plato, hay que añadirla aquí v)
        if objeto_mano is not None and not isinstance(objeto_mano, Plato):
            raise TypeError('El objeto en la mano debe ser un string')
        self.__objeto_mano = objeto_mano

    #x e y solo tienen getter porque se cambian mediante metodos propios (mover)
    @property
    def x(self):
        return self.__x
    @property
    def y(self):
        return self.__y

    #creamos el metodo casilla_frontal para saber que tiene delante el chef
    @property
    def casilla_frontal(self) -> tuple[int, int]:
        #Calculamos el centro del sprite (16x16) para evitar errores en bordes
        centro_x = self.__x + 8
        centro_y = self.__y + 8
        #Convertimos píxeles a índices de matriz (restando los 32px del tablero)
        col_actual = centro_x // 16
        fila_actual = (centro_y - 32) // 16
        #Sumamos el vector de dirección [dx, dy] para obtener la casilla adyacente
        fila_frente = fila_actual + self.__direccion[1]
        col_frente = col_actual + self.__direccion[0]
        return (fila_frente, col_frente)

    #Creamos el metodo de movimiento de los chefs. Lee las teclas de dirección, orienta al chef
    #y lo desplaza teniendo en cuenta su zona de juego
    def mover(self):
        velocidad = 2
        dx, dy = 0, 0
        # 1. Selección de controles según el identificador del chef
        if self.__id == 1:
            if pyxel.btn(pyxel.KEY_W): dy = -1
            elif pyxel.btn(pyxel.KEY_S): dy = 1
            elif pyxel.btn(pyxel.KEY_A): dx = -1
            elif pyxel.btn(pyxel.KEY_D): dx = 1
        else:
            if pyxel.btn(pyxel.KEY_UP): dy = -1
            elif pyxel.btn(pyxel.KEY_DOWN): dy = 1
            elif pyxel.btn(pyxel.KEY_LEFT): dx = -1
            elif pyxel.btn(pyxel.KEY_RIGHT): dx = 1
        # 2. Si se ha pulsado alguna tecla de movimiento
        if dx != 0 or dy != 0:
            # Siempre actualizamos hacia dónde mira, aunque choque con una encimera
            self.__direccion = [dx, dy]
            nueva_x = self.__x + dx * velocidad
            nueva_y = self.__y + dy * velocidad
            # 3. Límites horizontales (válidos para ambos chefs)
            if 0 <= nueva_x <= 176:
                self.__x = nueva_x
            # 4. Límites verticales exclusivos de cada zona de suelo
            if self.__id == 1 and 48 <= nueva_y <= 80:
                self.__y = nueva_y
            elif self.__id == 2 and 112 <= nueva_y <= 144:
                self.__y = nueva_y

    #creamos ahora un metodo para que el chef sepa si el jugador quiere actuar
    def quiere_actuar(self) -> bool:
        if self.__id == 1:
            return pyxel.btnp(pyxel.KEY_LSHIFT)
        else:
            return pyxel.btnp(pyxel.KEY_RSHIFT)

    #creamos el metodo para dibujar a los cheffs en la casilla que se encuentren
    def draw(self):
        if self.__direccion == [0, 1]:
            orientacion = "frente"
        elif self.__direccion == [0, -1]:
            orientacion = "espalda"
        elif self.__direccion == [1, 0]:
            orientacion = "derecha"
        else:
            orientacion = "izquierda"
            # Elegimos el diccionario según si lleva algo en la mano o no
        clave = (self.__id, orientacion)
        if self.__objeto_mano is None:
            u, v = SPRITES_CHEFS[clave]
        else:
            u, v = SPRITES_CHEFS_PLATO[clave]

        # Dibujamos el sprite (16x16) con el color 0 (negro) como transparente
        pyxel.blt(self.__x, self.__y, 0, u, v, TAMANO_CASILLA, TAMANO_CASILLA, 0)