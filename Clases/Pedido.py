"""
Nombre del archivo: Pedido.py
Autor: EYB
Fecha: 26/11/26
Carlos III de Madrid
"""
from Clases.Plato import Plato
from Constantes.Constantes import *
class Pedido:
    def __init__(self, nombre_plato:Plato):
        self.__nombre_plato = plato
        if not isinstance(nombre_plato, str):
            raise TypeError("El nombre de la receta debe ser un string")
        if nombre_plato not in RECETAS:
            raise ValueError(f"El plato '{nombre_receta}' no existe")

        datos = RECETAS[nombre_receta]
        tiempo = datos["tiempo"]
        puntos = datos["puntos"]
        penalizacion = datos["penalizacion"]
        requeridos = datos["ingredientes"]

        self.__plato = Plato(nombre_plato, requeridos)
        self.__tiempo_restante = tiempo
        self.__tiempo_maximo = tiempo
        self.__penalizacion = penalizacion
        self.__estado = "activo"

    @property
    def plato(self):
        return self.__plato

    @plato.setter
    def plato(self, nuevo_plato):
        if nuevo_plato not in RECETAS:
            raise ValueError(f"El plato '{nombre_receta}' no existe")
        self.__plato = nuevo_plato

    @property
    def tiempo_restante(self):
        return self.__tiempo_restante

    @tiempo_restante.setter
    def tiempo_restante(self, nuevo_tiempo):
        if not isinstance(nuevo_tiempo, (int, float)):
            raise TypeError("El tiempo restante debe ser un número")
        if nuevo_tiempo <= 0:
            self.__tiempo_restante = 0
            if self.__estado == "activo":
                self.__estado = "caducado"
        else:
            self.__tiempo_restante = nuevo_tiempo

    @property
    def tiempo_maximo(self):
        return self.__tiempo_maximo

    @property
    def puntos(self):
        return self.__puntos

    @puntos.setter
    def puntos(self, nuevos_puntos):
        if not isinstance(nuevos_puntos, (int, float)):
            raise TypeError("Los puntos deben ser un número")
        self.__puntos = nuevos_puntos

    @property
    def penalizacion(self):
        return self.__penalizacion

    @penalizacion.setter
    def penalizacion(self, nueva_penalizacion):
        if not isinstance(nueva_penalizacion, (int, float)):
            raise TypeError("La penalización debe ser un número")
        self.__penalizacion = nueva_penalizacion

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, nuevo_estado):
        if not isinstance(nuevo_estado, str):
            raise TypeError("El estado debe ser un string")
        estados_validos = ["activo", "completado", "caducado"]
        if nuevo_estado in estados_validos:
            self.__estado = nuevo_estado
        else:
            raise ValueError(f"Estado introducido no es válido")

    def actualizar_tiempo(self, delta=1):
        if delta < 0:
            raise ValueError("delta no puede ser negativo")
        if self.__estado != "activo":
            return
        self.tiempo_restante = self.__tiempo_restante - delta

    def marcar_completado(self):
        if self.__estado == "activo":
            self.__estado = "completado"

    def coincide_con_plato(self, plato_entregado):
        if plato_entregado is None:
            return False
        if not plato_entregado.completo():
            return False
        if plato_entregado.nombre != self.__plato.nombre:
            return False

        requerido_pedido = []
        for item in self.__plato.ingredientes_requeridos:
            if isinstance(item, str):
                requerido_pedido.append(item)

        ingredientes_plato_entregado = []
        for item in plato_entregado.ingredientes:
            if isinstance(item, str):
                ingredientes_plato_entregado.append(item)
            else:
                raise TypeError ("El ingrediente tiene que ser un string")

        if len(ingredientes_plato_entregado) != len(requerido_pedido):
            return False

        for ingrediente in requerido_pedido:
            if ingredientes_plato_entregado.count(ingrediente) != requerido_pedido.count(ingrediente):
                return False

        return plato_entregado.completo()


