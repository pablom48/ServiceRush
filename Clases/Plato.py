"""
Nombre del archivo: Plato.py
Autor: EYB
Fecha: 26/11/26
Carlos III de Madrid
"""
class Plato:

    def __init__(self, nombre:str):
        self.nombre = nombre
        self.ingredientes_requeridos = []
        self.ingredientes = []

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

    @property
    def ingredientes(self):
        return self.__ingredientes

    @ingredientes.setter
    def ingredientes(self, nueva_lista):
        if not isinstance(nueva_lista, list):
            raise TypeError("Los ingredientes deben ser una lista")
        self.__ingredientes = list(nueva_lista)

    @property
    def ingredientes_requeridos(self):
        return self.__ingredientes_requeridos

    @ingredientes_requeridos.setter
    def ingredientes_requeridos(self, nueva_lista):
        if not isinstance(nueva_lista, list):
            raise TypeError("Los ingredientes requeridos deben ser una lista")
        self.__ingredientes_requeridos = []
        if nueva_lista is not None:
            for item in nueva_lista:
                self.__ingredientes_requeridos.append(item)

    def agregar_ingrediente(self, ingrediente):
        if ingrediente is None:
            raise ValueError("El ingrediente no puede ser None")
        self.__ingredientes.append(ingrediente)

    def quitar_ingredientes(self):
        self.__ingredientes = []

    def completo(self):
        if len(self.__ingredientes) != len(self.__ingredientes_requeridos):
            return False

        for requerido in self.__ingredientes_requeridos:
            if requerido not in self.__ingredientes:
                return False

        return True

    def obtener_receta_valida(self, recetas, aparato=None):
        actuales = []
        for item in self.__ingredientes:
            actuales.append(self.__extraer_identificador(item))

        for nombre_receta in recetas:
            datos = recetas[nombre_receta]
            requeridos = datos["ingredientes"]
            aparato_requerido = datos["aparato"]

            aparato_ok = True
            if aparato is not None and aparato_requerido is not None:
                if aparato != aparato_requerido:
                    aparato_ok = False

            longitud_ok = True
            if len(actuales) != len(requeridos):
                longitud_ok = False

            coincide = False
            if aparato_ok and longitud_ok:
                coincide = True
                for req in requeridos:
                    if actuales.count(req) != requeridos.count(req):
                        coincide = False

            if coincide:
                return nombre_receta

        return None

    def __extraer_identificador(self, item):
        if isinstance(item, Ingrediente):
            if item.estado == "cortado":
                return item.nombre + "_cortado"
            return item.nombre
        return str(item)

