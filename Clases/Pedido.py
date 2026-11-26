"""
Nombre del archivo: Pedido.py
Autor: EYB
Fecha: 26/11/26
Carlos III de Madrid
"""
from Clases.Plato import Plato
class Pedido:
    def __init__(self, plato:Plato):
        self.__plato = plato
        self.__tiempo_restante = 60
        self.__tiempo_maximo = 60
        self.__puntos = 100
        self.__estado = "activo"

    @property
    def plato(self):
        return self.__plato

    @plato.setter
    def plato(self, nuevo_plato):
        self.__plato = nuevo_plato

    @property
    def tiempo_restante(self):
        return self.__tiempo_restante

    @tiempo_restante.setter
    def tiempo_restante(self, nuevo_tiempo):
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
        self.__puntos = nuevos_puntos

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, nuevo_estado):
        estados_validos = ["activo", "completado", "caducado"]
        if nuevo_estado in estados_validos:
            self.__estado = nuevo_estado

    def actualizar_tiempo(self, delta=1):
        if self.__estado != "activo":
            return

        self.tiempo_restante = self.__tiempo_restante - delta

    def marcar_completado(self):
        if self.__estado == "activo":
            self.__estado = "completado"

    def coincide_con_plato(self, plato_entregado):
        if plato_entregado is None:
            return False
        return plato_entregado.esta_completo()
