"""
Nombre del archivo: Juego.py
Autor: EYB
Fecha: 23/11/26
Carlos III de Madrid
"""
import random
import pyxel
from Clases.Estacion import Estacion
from Clases.Chef import Chef
from Constantes.Constantes import *
from Clases.Ingrediente import Ingrediente
from Clases.Plato import Plato
from Clases.Pedido import Pedido
class Juego:

    """Se encarga de gestionar la partida, el tablero, los chefs y los pedidos"""

    def __init__(self):
        self.__tablero = []
        self.__chef1 = Chef(1)
        self.__chef2 = Chef(2)
        self.__puntuacion = 0
        self.__fallos = 0
        self.__tiempo_restante = DURACION_SERVICIO*FPS
        self.__nivel_actual = 1
        self.__pedidos_espera = []
        self.__estado_juego = "inicio"
        self.__pedidos_nivel_total = PEDIDOS_NIVEL_INICIAL
        self.__pedidos_generados = 0
        self.__siguiente_pedido = FPS*TIEMPO_PRIMER_PEDIDO
        self.__puntos_nivel = 0
        #crea la matriz del mapa de cocina a partir de MAPA_COCINA en la clase de constantes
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


    #getters para las distintas variables dentro de la partida
    @property
    def tablero(self):
        return self.__tablero
    @property
    def puntuacion(self):
        return self.__puntuacion
    @property
    def fallos(self):
        return self.__fallos
    @property
    def tiempo_restante(self):
        return self.__tiempo_restante
    @property
    def nivel_actual(self):
        return self.__nivel_actual
    @property
    def pedidos_espera(self):
        return self.__pedidos_espera
    @property
    def estado_juego(self):
        return self.__estado_juego
    @property
    def pedidos_nivel_total(self):
        return self.__pedidos_nivel_total
    @property
    def pedidos_generados(self):
        return self.__pedidos_generados
    @property
    def siguiente_pedido(self):
        return self.__siguiente_pedido
    @property
    def puntos_nivel(self):
        return self.__puntos_nivel


    #va actualizando la partida y lo que se presenta de forma visual de forma constante
    def actualizar(self):
        #si el estado es el comienzo, solo esta la opción de empezar una partida nueva
        if self.__estado_juego == "inicio":
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.__estado_juego = "jugando"
        #si estamos, tenemos que llamar a todas las acciones grandes que mueven el juego
        elif self.__estado_juego == "jugando":
            if self.__tiempo_restante > 0:
                self.__tiempo_restante -= 1
            if self.__tiempo_restante == 0:
                self.__estado_juego = "fin_nivel"
                pyxel.play(0, SONIDO_FIN_NIVEL)
                return
            self.__chef1.mover()
            self.__chef2.mover()
            if self.__chef1.quiere_actuar():
                self.__actuar(self.__chef1)
            if self.__chef2.quiere_actuar():
                self.__actuar(self.__chef2)
            self.__generar_pedidos()
            self.__actualizar_pedidos()
        #si se termina el nivel, se puede seguir o salir
        elif self.__estado_juego == "fin_nivel":
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.__siguiente_nivel()
            if pyxel.btnp(pyxel.KEY_ESCAPE):
                pyxel.quit()
        #si terminamos la partida, se puede salir o empezar otra
        elif self.__estado_juego == "game_over":
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.__reiniciar_partida()
            if pyxel.btnp(pyxel.KEY_ESCAPE):
                pyxel.quit()

    #establecemos los cambios necesarios para el siguiente nivel
    #reiniciamos las variables como el temporizador, pedidos, contenido y posición
    def __siguiente_nivel(self):
        self.__nivel_actual += 1
        self.__tiempo_restante = DURACION_SERVICIO * FPS
        self.__pedidos_espera = []
        self.__pedidos_nivel_total = PEDIDOS_NIVEL_INICIAL + (self.__nivel_actual - 1)
        self.__pedidos_generados = 0
        self.__siguiente_pedido = FPS * TIEMPO_PRIMER_PEDIDO
        self.__puntos_nivel = 0
        #con este bucle limpiamos todas las estaciones
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                estacion = self.__tablero[fila][col]
                if estacion is not None:
                    estacion.retirar_contenido()
        #colocamos a los chefs en su sitio
        self.__chef1 = Chef(1)
        self.__chef2 = Chef(2)
        self.__estado_juego = "jugando"

    #creamos pedidos nuevos a lo largo del nivel hasta que se llega al máximo o límite en espera
    def __generar_pedidos(self):
        if self.__pedidos_generados < self.__pedidos_nivel_total:
            if self.__siguiente_pedido > 0:
                self.__siguiente_pedido -= 1
            if self.__siguiente_pedido == 0 and len(self.__pedidos_espera) < MAX_PEDIDOS_ESPERA:
                #tuvimos que buscar una forma mas corta de hacer esto
                # para no usar un bucle y entontramos estos comandos:
                receta = random.choice(list(RECETAS.keys()))
                nuevo = Pedido(receta)
                self.__pedidos_espera.append(nuevo)
                self.__pedidos_generados += 1
                self.__siguiente_pedido = (
                        (DURACION_SERVICIO * FPS - TIEMPO_PRIMER_PEDIDO * FPS) // self.__pedidos_nivel_total)

    #actualizamos el estado de los pedidos activos, aplica penalizaciones y analiza la posibilidad de seguir jugando
    def __actualizar_pedidos(self):
        activos = []
        for pedido in self.__pedidos_espera:
            pedido.actualizar_tiempo()
            if pedido.estado == "caducado":
                pyxel.play(0, SONIDO_ESTROPEADO)
                self.__fallos += 1
                self.__puntuacion -= pedido.penalizacion
                self.__puntos_nivel -= pedido.penalizacion
                if self.__puntuacion <= 0:
                    self.__puntuacion = 0
            if pedido.estado == "activo":
                activos.append(pedido)
        self.__pedidos_espera = activos
        if self.__fallos >= MAX_FALLOS:
            self.__estado_juego = "game_over"
            pyxel.play(0, SONIDO_ESTROPEADO)


    #llama a los métodos para dibujar las distintas partes del juego: tablero, suelo, estaciones y chefs.
    def dibujar(self):
        pyxel.cls(0) # para limpiar la pantalla(si no salia el dibujo mal)
        self.__dibujar_suelo_cocina()
        self.__dibujar_estaciones()
        self.__chef1.dibujar()
        self.__chef2.dibujar()
        self.__dibujar_tablero_superior()
        if self.__estado_juego == "inicio":
            self.__dibujar_pantalla_inicio()

    #dibujamos la parte superior, con las puntuaciones, pedidos y tiempo
    def __dibujar_tablero_superior(self):
        pyxel.rect(0,0, ANCHO, ALTO_TABLERO, 11)
        pyxel.line(0, ALTO_TABLERO - 1, ANCHO, ALTO_TABLERO - 1, 9)
        pyxel.text(144, 3, f'PTS: {self.__puntuacion}', 16)
        pyxel.text(144,13, f'ERR: {self.__fallos}', 16)
        pyxel.text(144, 23, f'TMP: {self.__tiempo_restante//FPS}', 16)
        i=0
        for pedido in self.__pedidos_espera:
            pedido.dibujar(2 + i * 46, 2)
            i+=1
        #añadimos aqui para dibujar la pantalla de dinal de nivel y de game over
        if self.__estado_juego == "fin_nivel":
            #dibujamos un pistit grande con el texto que queremos poner
            pyxel.rect(ANCHO//2 - 60, ALTO_TOTAL//2 -44, 120, 120, 35)
            pyxel.rect(ANCHO // 2 - 60, ALTO_TOTAL // 2 - 29, 120, 105, 37)
            text1 = "SIGUIENTE SERVICIO"
            pyxel.text(ANCHO//2-len(text1)*2, ALTO_TOTAL//2 -14, text1, 61)
            #ponemos los puntos y el nivel
            text2 = (f'NIVEL {self.__nivel_actual} COMPLETADO PUNTOS: {self.__puntuacion}')
            pyxel.text(ANCHO//2-len(text2)*2, ALTO_TOTAL//2 -4,text2 , 61)
            u, v = SPRITES_ESTRELLAS
            #dibujamos las estrellas conseguidas
            for i in range(self.__calcular_estrellas()):
                pyxel.blt(ANCHO//2 - 40 + i*20, ALTO_TOTAL//2 + 7, 0, u, v, CASILLA, CASILLA, 0)
            text3 = ("PARA CONTINUAR PULSE ENTER")
            pyxel.text(ANCHO // 2 - len(text3)*2, ALTO_TOTAL // 2 + 26, text3, 61)
            text3 = ("PARA SALIR PULSE ESC")
            pyxel.text(ANCHO // 2 - len(text3) * 2, ALTO_TOTAL // 2 + 34, text3, 61)
            #creamos la pantalla de game over en rojo y negro en vez de amarillo
        if self.__estado_juego == "game_over":
            pyxel.rect(ANCHO//2 - 60, ALTO_TOTAL//2 -44, 120, 120, 14)
            pyxel.rect(ANCHO // 2 - 60, ALTO_TOTAL // 2 - 29, 120, 105, 15)
            text1 = "GAME OVER"
            pyxel.text(ANCHO//2-len(text1)*2, ALTO_TOTAL//2 -16, text1, 1)
            text3 = ("PARA REINICIAR PULSE ENTER")
            pyxel.text(ANCHO // 2 - len(text3) * 2, ALTO_TOTAL // 2 + 36, text3, 1)
            text3 = ("PARA SALIR PULSE ESC")
            pyxel.text(ANCHO // 2 - len(text3) * 2, ALTO_TOTAL // 2 + 44, text3, 1)
            u, v = SPRITES_ESTRELLAS
            for i in range(self.__calcular_estrellas()):
                pyxel.blt(ANCHO//2 - 40 + i*20, ALTO_TOTAL//2 + 7, 0, u, v, CASILLA, CASILLA, 0)
    #creamos un metodo para la pantalla de inicio

    def __dibujar_pantalla_inicio(self):
        pyxel.rect(ANCHO // 2 - 60, ALTO_TOTAL // 2 - 44, 120, 120, 35)
        pyxel.rect(ANCHO // 2 - 60, ALTO_TOTAL // 2 - 29, 120, 105, 37)
        text1 = "SERVICE RUSH"
        pyxel.text(ANCHO // 2 - len(text1) * 2, ALTO_TOTAL // 2 - 14, text1, 61)
        text2 = ('CHEF1 : WASD Y LSHIFT')
        pyxel.text(ANCHO // 2 - len(text2) * 2, ALTO_TOTAL // 2 , text2, 61)
        text2 = ('CHEF2: FLECHAS Y RSHIFT')
        pyxel.text(ANCHO // 2 - len(text2) * 2, ALTO_TOTAL // 2 + 8, text2, 61)

        text3 = "PARA COMENZAR PULSE ENTER"
        pyxel.text(ANCHO // 2 - len(text3) * 2, ALTO_TOTAL // 2 + 26, text3, 61)

    #dibuja las estaciones acorde a su posición en el tablero
    def __dibujar_estaciones(self):
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                estacion = self.__tablero[fila][col]
                if estacion is not None:
                    estacion.dibujar(ALTO_TABLERO)

    #rellena el área de la cocina con el suelo de los sprites.
    def __dibujar_suelo_cocina(self):
        suelo_u, suelo_v = SPRITES_ESTACIONES["SU"]
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                x = col * CASILLA
                y = ALTO_TABLERO + fila * CASILLA
                pyxel.blt(x, y, 0, suelo_u, suelo_v, CASILLA, CASILLA)

    #creamos los metodos para que los chefs actuen con las estaciones
    #los dividimos en 3, este primero identifica la estacion y elige entre si tiene plato o no
    def __actuar(self, chef):
        #sacamos la estacion que tiene delante de casilla frontal
        fila, col = chef.casilla_frontal
        if 0 > fila or fila >= FILAS_COCINA:
            return None
        if 0 > col or col >= COLUMNAS_COCINA:
            return None
        estacion = self.__tablero[fila][col]
        if estacion is None:
            return None
        #ahora redirigimos a un metodo u otro en funcion de si tiene objetos en las manos o no el chef
        if chef.plato_mano is None:
            self.__actuar_sin_plato(chef, estacion)
        else:
            self.__actuar_con_plato(chef, estacion)


    #se encarga de cuando el chef recoge un plato nuevo de la pila, o uno que esté en la encimera
    def __actuar_sin_plato(self, chef, estacion):
        if estacion.tipo == "Pila":
            plato = Plato()
            chef.plato_mano = plato
        elif estacion.tipo == "Encimera" or estacion.tipo == "Paso":
            if not estacion.esta_libre():
                chef.plato_mano = estacion.retirar_contenido()
        else:
            return None


    #controla el dejar, cortar, cocinar, tirar o entregar según la estación en frente del chef
    def __actuar_con_plato(self, chef, estacion):
        #si es encimera se puede dejar el plato
        if estacion.tipo == "Encimera" or estacion.tipo == "Paso":
            if estacion.esta_libre():
                estacion.poner_contenido(chef.plato_mano)
                chef.plato_mano = None
            else:
                if (estacion.contenido.nombre == "vacio" and chef.plato_mano.nombre
                        == "vacio" and len(chef.plato_mano.ingredientes) > 0):
                    for i in chef.plato_mano.ingredientes:
                        estacion.contenido.agregar_ingrediente(i)
                    chef.plato_mano.vaciar()
        #si es un cajon se puede coger el ingrediente que contenga
        elif estacion.tipo == "Cajon":
            #añade al plato un ingediente del cajón
            if chef.plato_mano.nombre == "vacio":
                if estacion.ingrediente_fijo is not None:
                    ingrediente = Ingrediente(estacion.ingrediente_fijo)
                    chef.plato_mano.agregar_ingrediente(ingrediente)
        #si es la basura, vaciamos el plato
        elif estacion.tipo == "Basura":
            if chef.plato_mano.nombre == "vacio" and chef.plato_mano.ingredientes == []:
                return None
            chef.plato_mano.vaciar()
        #si es la tabla llamamos a su metodo propio
        elif estacion.tipo == "Tabla":
            self.__usar_tabla(chef, estacion)
        #y con la batidora y entrega tambien llamamos a sus metodos
        elif estacion.tipo == "Batidora" or estacion.tipo == "Sarten":
            self.__usar_aparato(chef, estacion)
        elif estacion.tipo == "Entrega":
            self.__entregar_plato(chef)


    #verifica si el plato entregado coincide con el pedido, controla la puntuación
    def __entregar_plato(self, chef):
        if chef.plato_mano.esta_vacio():
            return None
        for pedido in self.__pedidos_espera:
            if pedido.coincide_con_plato(chef.plato_mano) == True:
                pyxel.play(0, SONIDO_ENTREGA)
                pedido.marcar_completado()
                self.__puntuacion += pedido.puntos
                self.__puntos_nivel += pedido.puntos
                self.__pedidos_espera.remove(pedido)
                chef.plato_mano = None
                return True

        #si no coincidese suma fallo
        chef.plato_mano = None
        self.__fallos +=1
        pyxel.play(0, SONIDO_ESTROPEADO)
        if self.__fallos >= MAX_FALLOS:
            self.__estado_juego = "game_over"
        return False


    #corta los ingredientes que se pueden cortar en la tabla o coge los que están ya cortados
    def __usar_tabla(self, chef, estacion):
        if estacion.esta_libre():
            if chef.plato_mano.nombre == "vacio" and len(chef.plato_mano.ingredientes) > 0:
                en_tabla = []
                #si los ingredientes se pueden cortar se cortan instantaneos, si no se colocan y ya.
                #ponemos sonido de corte
                for elemento in chef.plato_mano.ingredientes:
                    if elemento.nombre in PUEDE_CORTAR:
                        elemento.estado = "cortado"
                    en_tabla.append(elemento)
                estacion.poner_contenido(en_tabla)
                pyxel.play(0,SONIDO_CORTAR)
                chef.plato_mano.vaciar()
        #si ya estan los ingredientes cortados se recogen
        elif not estacion.esta_libre() and chef.plato_mano.esta_vacio():
            contenido_tabla = estacion.retirar_contenido()
            if isinstance(contenido_tabla, list):
                for elem in contenido_tabla:
                    if isinstance(elem, Ingrediente):
                        chef.plato_mano.agregar_ingrediente(elem)


    #combrueba la receta que requiere batidora o sartén y si los ingredientes coinciden, y al final saca el plato final
    def __usar_aparato(self, chef, estacion):
        if estacion.esta_libre():
            #usamos la batidora o la sarten, y usamos los diccionarios para comprobar als recetas
            if chef.plato_mano.nombre == "vacio" and len(chef.plato_mano.ingredientes) > 0:
                if estacion.tipo == "Batidora":
                    aparato = "batidora"
                else:
                    aparato = "sarten"
                receta = chef.plato_mano.comprobar_receta(aparato)
                #si acierta la receta te la crea, si la fallas te crea la receta estropeada
                if receta is not None:
                    estacion.poner_contenido(receta)
                    pyxel.play(0, SONIDO_RECETA)
                    chef.plato_mano.ingredientes = []
                if receta is None:
                    estacion.poner_contenido("estropeado")
                    chef.plato_mano.ingredientes = []
                    pyxel.play(0, SONIDO_ESTROPEADO)
        # si la estacion ya tiene una receta hecha, la coge con el plato
        else:
            if chef.plato_mano.nombre == "vacio" and len(chef.plato_mano.ingredientes) == 0:
                chef.plato_mano.nombre = estacion.contenido
                estacion.retirar_contenido()

    #aqui creamos un metodo para calcular las estrellas dadas al finalizar el nivel
    def __calcular_estrellas(self):
        porcentaje = self.__puntos_nivel / (self.__pedidos_nivel_total * 11)
        if porcentaje > UMBRAL_3_ESTRELLAS:
            return 3
        elif porcentaje > UMBRAL_2_ESTRELLAS:
            return 2
        else:
            return 1
    #ambien tenemos que hacer un metodo que reinicie el juego si se quiere empezar de cero
    def __reiniciar_partida(self):
        #casi lo mismo que siguiente nivel, pero reiniciamos algun contador mas (puntos totales...)
        self.__puntuacion = 0
        self.__puntos_nivel = 0
        self.__fallos = 0
        self.__nivel_actual = 1
        self.__pedidos_nivel_total = PEDIDOS_NIVEL_INICIAL
        self.__pedidos_generados = 0
        self.__tiempo_restante = DURACION_SERVICIO * FPS
        self.__pedidos_espera = []
        self.__siguiente_pedido = FPS * TIEMPO_PRIMER_PEDIDO
        for fila in range(FILAS_COCINA):
            for col in range(COLUMNAS_COCINA):
                estacion = self.__tablero[fila][col]
                if estacion is not None:
                    estacion.retirar_contenido()
        self.__chef1 = Chef(1)
        self.__chef2 = Chef(2)
        self.__estado_juego = "jugando"

