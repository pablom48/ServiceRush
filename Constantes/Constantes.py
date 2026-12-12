"""created by Pablo Martinez in Nov 2026
Universidad Carlos III de Madrid
"""
#dimensiones, cuadricula, etc
ANCHO = 192
ALTO_TOTAL = 176
ESCALA = 4
FPS = 30
VELOCIDAD = 2

ALTO_TABLERO = 32
ALTO_COCINA = 144
CASILLA= 16
FILAS_COCINA = 9
COLUMNAS_COCINA = 12

#limites usados para definir de donde a donde pueden anda los cocineros
LIMITE_INFERIOR_UNO =48
LIMITE_INFERIOR_DOS = 112
LIMITE_SUPERIOR_UNO = 80
LIMITE_SUPERIOR_DOS = 144
LIMITE_LATERAL = 176

#tiempos y pedidos
DURACION_SERVICIO = 180
MAX_FALLOS = 3
MAX_PEDIDOS_ESPERA = 3
TIEMPO_PRIMER_PEDIDO = 3
PEDIDOS_NIVEL_INICIAL = 4


#posición inicial de cada chef en (columna, fila)
POS_INICIAL_01 = (6,2)
POS_INICIAL_02 = (6,6)

RUTA_RECURSOS = "Pyxel/SR.pyxres"
RUTA_PALETA = "Pyxel/SR.pyxpal"

#recetas y toda su información
RECETAS = {
    "gazpacho":{
        "ingredientes": [("tomate","cortado"), ("cebolla","cortado")],
        "aparato": "batidora",
        "puntos": 10,
        "tiempo": 48,
        "penalizacion": 5,},
    "tortilla":{
        "ingredientes": [("patata","cortado"),("cebolla","cortado"), ("huevo","crudo")],
        "aparato": "sarten",
        "puntos": 12,
        "tiempo": 60,
        "penalizacion": 6,},
    "huevos rotos":{
        "ingredientes": [("patata","cortado"),("huevo","crudo"), ("chorizo","cortado")],
        "aparato": "sarten",
        "puntos": 12,
        "tiempo": 60,
        "penalizacion": 6,},
    }

#ingredientes crudos
INGREDIENTES = ["cebolla", "huevo", "chorizo", "tomate", "patata"]
ESTACIONES = ["Cajon", "Tabla", "Batidora", "Sarten", "Pila", "Entrega",
              "Basura", "Encimera", "Pared", "Paso"]
#Mapa de la cocina. CE = cebolla, HU = huevo, CH = chorizo, EC = Encimera, TA = Tabla, PA = patata,
#TO = Tomate, SA = sarten, BA = batidora, PL = pila, EN = entrega, BS = basura, PS = paso, PR = pared
# SU = suelo
MAPA_COCINA =[
    ["CE", "HU", "CH", "EC", "TA", "EC", "BA", "EC", "EC", "EC", "EC", "EN"],  # Fila 0
    ["SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU"],  # Fila 1
    ["SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU"],  # Fila 2
    ["SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU"],  # Fila 3
    ["PR", "PS", "PR", "PS", "PR", "BS", "PR", "PS", "PR", "PR", "PS", "PR"],  # Fila 4
    ["SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU"],  # Fila 5
    ["SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU"],  # Fila 6
    ["SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU", "SU"],  # Fila 7
    ["TO", "PA", "EC", "EC", "EC", "TA", "EC", "SA", "EC", "PL", "EC", "EC"]   # Fila 8
]
#para tenerlos a mano para hacer los draw, los dibujos de cada estación en coordenadas
SPRITES_ESTACIONES = {
    "CE": (0, 144), "HU": (48, 128), "CH": (32, 128), "PA": (16, 144), "TO": (16, 128),

    "SU": (48, 64), "EC": (16, 48), "PS": (16, 48), "PR": (0, 80),

    "BS": (0, 48), "BA": (16, 80), "PL": (48, 80), "SA": (32, 80), "EN": (16, 112), "TA": (0, 112),

}

#aqui los dibujos de los chefs con y sin plato
SPRITES_CHEFS ={
    (1, "frente"): (0, 0),
    (1, "espalda"): (16, 0),
    (1, "derecha"): (32, 0),
    (1, "izquierda"): (48, 0),
    (2, "frente"): (0, 16),
    (2, "espalda"): (16, 16),
    (2, "derecha"): (32, 16),
    (2, "izquierda"): (48, 16),
}
SPRITES_CHEFS_PLATO ={
    (1, "frente"): (64, 0),
    (1, "espalda"): (80, 0),
    (1, "derecha"): (96, 0),
    (1, "izquierda"): (112, 0),
    (2, "frente"): (64, 16),
    (2, "espalda"): (80, 16),
    (2, "derecha"): (96, 16),
    (2, "izquierda"): (112, 16),
}
#mas sprites de los ingretientes ahora
SPRITES_INGREDIENTES ={
    ("tomate", "crudo"): (0, 32),
    ("tomate", "cortado"): (16, 96),
    ("patata", "crudo"): (16, 32),
    ("patata", "cortado"): (0, 96),
    ("cebolla", "crudo"): (32, 48),
    ("cebolla", "cortado"): (32, 96),
    ("chorizo", "crudo"): (0, 64),
    ("chorizo", "cortado"): (48, 96),
    ("huevo", "crudo"): (32, 32)
}
#ponemos aqui la ubicación de los sprites de los platos y recetas
SPRITES_PLATO = {
    "vacio": (48, 32),
    "tortilla": (16, 64),
    "gazpacho": (48, 48),
    "huevos rotos": (32, 64),
    "estropeado": (32,144)
}
SPRITES_RECETAS = {
    "gazpacho": (64, 96),
    "huevos rotos": (80, 96),
    "tortilla": (96, 96),
    "estropeado": (112,96)
}
#las rotaciones y posiciones para que los ingredientes no se alineen perfectos, y se vean mejor
NUMERO_DE_ROTACIONES = 5
ROTACIONES_INGREDIENTES =[(0,-3),(0,0),(3,0),(0,3),(-3,0)]

#la traducción de las abreviaturas del mapa
CODIGOS_A_TIPO = {
    "CE": "Cajon",
    "HU": "Cajon",
    "CH": "Cajon",
    "PA": "Cajon",
    "TO": "Cajon",
    "TA": "Tabla",
    "BA": "Batidora",
    "SA": "Sarten",
    "PL": "Pila",
    "EN": "Entrega",
    "BS": "Basura",
    "EC": "Encimera",
    "PR": "Pared",
    "PS": "Paso",
}
CODIGOS_A_INGREDIENTE = {
    "CE": "cebolla",
    "HU": "huevo",
    "CH": "chorizo",
    "PA": "patata",
    "TO": "tomate",
}
#los estados de pedido, y los alimentos que se pueden cortar
ESTADOS_PEDIDO = ["activo","completado","caducado"]
ESTADOS = ["crudo", "cortado","triturado","cocinado"]
PUEDE_CORTAR = ["chorizo","patata","cebolla","tomate"]

#tamaños para los post-its de los pedidos
TAMANO_COMANDA_X = 44
TAMANO_COMANDA_Y = 28

#sobre las estrellas
SPRITES_ESTRELLAS = (32,112)

UMBRAL_3_ESTRELLAS = (75/100)
UMBRAL_2_ESTRELLAS = (40/100)

SONIDO_CORTAR = 0
SONIDO_RECETA = 1
SONIDO_ENTREGA = 2
SONIDO_ESTROPEADO = 3
SONIDO_FIN_NIVEL = 4