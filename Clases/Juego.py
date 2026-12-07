"""
Nombre del archivo: Juego.py
Autor: EYB
Fecha: 23/11/26
Carlos III de Madrid
"""
import pyxel
from Clases.Estacion import Estacion
from Clases.Chef import Chef
from Constantes.Constantes import *
from Clases.Ingrediente import Ingrediente
from Clases.Plato import Plato
class Juego:

    def __init__(self):
        self.__tablero = []
        self.__chef1 = Chef(1)
        self.__chef2 = Chef(2)
        self.__puntuacion = 0
        self.__fallos = 0
        self.__tiempo_restante = DURACION_SERVICIO*FPS
        self.__nivel_actual = 1
        self.__pedidos_espera = []
        for fila in range(FILAS_COCINA):
            fila_actual = []
            for col in range(COLUMNAS_COCINA):
                simbolo = MAPA_COCINA[fila][col]
                if simbolo == "SU":
                    fila_actual.append(None)
                else:
                    tipo_estacion = CODIGOS_A_TIPO[simbolo]
                    estacion = Estacion(tipo_estacion, fila, col, simbolo)
                    if simbolo in CODIGOS_A_INGREDIENTE:
                        estacion.ingrediente_fijo = CODIGOS_A_INGREDIENTE[simbolo]
                    fila_actual.append(estacion)
            self.__tablero.append(fila_actual)

    @property
    def tablero(self):
        return self.__tablero
    def actualizar(self):
        if self.__tiempo_restante > 0:
            self.__tiempo_restante -= 1
        self.__chef1.mover()
        self.__chef2.mover()
        """if self.__chef1.quiere_actuar():
            self.__accion_contextual_chef(self.__chef1)
        if self.__chef2.quiere_actuar():
            self.__accion_contextual_chef(self.__chef2)"""


    def dibujar(self):
        pyxel.cls(0) # para limpiar la pantalla(si no salia el dibujo mal)
        self.__dibujar_suelo_cocina()
        self.__dibujar_estaciones()
        self.__chef1.dibujar()
        self.__chef2.dibujar()
        self.__dibujar_items_chefs()
        self.__dibujar_tablero_superior()


    def __dibujar_tablero_superior(self):
        pyxel.rect(0,0, ANCHO, ALTO_TABLERO, 11)
        pyxel.line(0, ALTO_TABLERO - 1, ANCHO, ALTO_TABLERO - 1, 9)
        pyxel.text(3, 3, f'PUNTUACION: {self.__puntuacion}', 16)
        pyxel.text(3,13, f'FALLOS: {self.__fallos}', 16)
        pyxel.text(3, 23, f'TIEMPO RESTANTE: {self.__tiempo_restante//30}', 16)

    def __dibujar_estaciones(self):
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                estacion = self.__tablero[fila][col]
                if estacion is not None:
                    estacion.dibujar(ALTO_TABLERO)

    def __dibujar_suelo_cocina(self):
        suelo_u, suelo_v = SPRITES_ESTACIONES["SU"]
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                x = col * CASILLA
                y = ALTO_TABLERO + fila * CASILLA
                pyxel.blt(x, y, 0, suelo_u, suelo_v, CASILLA, CASILLA)

    def __dibujar_items_chefs(self):
        for chef in (self.__chef1, self.__chef2):
            if chef.plato_mano is not None:
                self.__dibujar_item_en_casilla(chef.plato_mano, chef.x, chef.y - 8)

    def __accion_contextual_chef(self, chef):
        fila_obj, col_obj = chef.casilla_frontal
        if fila_obj < 0 or fila_obj >= FILAS_COCINA:
            return
        if col_obj < 0 or col_obj >= COLUMNAS_COCINA:
            return
        if MAPA_COCINA[fila_obj][col_obj] == "SU":
            return

        estacion = self.__tablero[fila_obj][col_obj]
        if estacion is None:
            return

        tipo = estacion.tipo
        x_casilla = col_obj * CASILLA
        y_casilla = ALTO_TABLERO + fila_obj * CASILLA
        if chef.manos_libres():
            if tipo == "Cajon":
                if estacion.ingrediente_fijo is not None:
                    chef.ingrediente_mano = Ingrediente(estacion.ingrediente_fijo, x_casilla, y_casilla)
            elif tipo == "Pila":
                chef.plato_mano = Plato("vacio", [])
            elif tipo in ("Batidora", "Sarten"):
                return
            elif tipo not in ("Pared", "Entrega", "Basura"):
                if not estacion.esta_libre():
                    item = estacion.retirar_contenido()
                    if isinstance(item, Plato):
                        chef.plato_mano = item
                    else:
                        chef.ingrediente_mano = item
            return

        if chef.lleva_ingrediente() and not chef.lleva_plato():
            if tipo == "Basura":
                chef.ingrediente_mano = None
            elif tipo == "Tabla":
                if estacion.esta_libre():
                    ing = chef.ingrediente_mano
                    if isinstance(ing, Ingrediente):
                        ing.estado = "cortado"
                        ing.x = x_casilla
                        ing.y = y_casilla
                    estacion.poner_contenido([ing])
                    chef.ingrediente_mano = None

            elif tipo in ("Batidora", "Sarten"):
                ing = chef.ingrediente_mano
                if isinstance(ing, Ingrediente):
                    ing.x = x_casilla
                    ing.y = y_casilla
                if estacion.esta_libre():
                    estacion.poner_contenido([ing])
                    chef.ingrediente_mano = None
                elif isinstance(estacion.contenido, list):
                    estacion.contenido.append(chef.ingrediente_mano)
                    chef.ingrediente_mano = None
            elif tipo in ("Encimera", "Paso"):
                if estacion.esta_libre():
                    ing = chef.ingrediente_mano
                    if isinstance(ing, Ingrediente):
                        ing.x = x_casilla
                        ing.y = y_casilla
                    estacion.poner_contenido(ing)
                    chef.ingrediente_mano = None

            return

        if chef.lleva_plato():
            plato_chef = chef.plato_mano
            if tipo == "Basura":
                plato_chef.quitar_ingredientes()
                plato_chef.ingredientes_requeridos = []
                plato_chef.nombre = "vacio"
            elif tipo in ("Batidora", "Sarten"):
                if not estacion.esta_libre() and isinstance(estacion.contenido, list):
                    preparacion = estacion.retirar_contenido()
                    nombres_prep = []
                    for elem in preparacion:
                        if isinstance(elem, Ingrediente):
                            if elem.estado == "cortado":
                                nombres_prep.append(elem.nombre + "_cortado")
                            else:
                                nombres_prep.append(elem.nombre)
                        else:
                            nombres_prep.append(str(elem))

                    plato_temp = Plato("temporal")
                    plato_temp.ingredientes = nombres_prep
                    if tipo == "Batidora":
                        aparato_actual = "batidora"

                    else:
                        aparato_actual = "sarten"
                    receta_valida = plato_temp.obtener_receta_valida(RECETAS, aparato_actual)
                    if receta_valida is not None:
                        plato_chef.nombre = receta_valida
                        plato_chef.ingredientes_requeridos = RECETAS[receta_valida]["ingredientes"]
                        plato_chef.ingredientes = nombres_prep

        elif tipo in ("Encimera", "Paso"):
            if estacion.esta_libre():
                estacion.poner_contenido(plato_chef)
                chef.plato_mano = None

    def __dibujar_item_en_casilla(self, item, x, y):
        if item is None:
            return

        if isinstance(item, Plato):
            clave_plato = item.nombre
            if clave_plato in SPRITES_PLATO:
                u, v = SPRITES_PLATO[clave_plato]
                pyxel.blt(x, y, 0, u, v, CASILLA, CASILLA, 0)
            return

        if isinstance(item, Ingrediente):
            clave_ingrediente = (item.nombre, item.estado)
            if clave_ingrediente in SPRITES_INGREDIENTES:
                u, v = SPRITES_INGREDIENTES[clave_ingrediente]
                pyxel.blt(x, y, 0, u, v, CASILLA, CASILLA, 0)
            return

        if isinstance(item, list):
            cantidad = len(item)
            if cantidad > 0:
                ultimo_item = item[cantidad - 1]
                self.__dibujar_item_en_casilla(ultimo_item, x, y)
