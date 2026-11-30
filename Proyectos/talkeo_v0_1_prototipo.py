"""
Talkeo! Mision Campus - version 0.1 (prototipo)
Programacion I (V2213) - CUGDL
Primer intento: todo junto en un solo bloque, sin funciones.
"""

import random

# mapa de 3x3 (P = player, B = beacon, C = colaboracion, R = ruido, M = meta)
mapa = [
    ["P", ".", "B"],
    [".", "R", "."],
    ["C", ".", "M"]
]

fila = 0
col = 0
energia = 10
puntos = 0
aliados = 0

print("TALKEO! MISION CAMPUS")
print("Usa w a s d para moverte")

while energia > 0:
    # dibujar el mapa
    for f in range(3):
        linea = ""
        for c in range(3):
            if f == fila and c == col:
                linea = linea + "[T] "
            else:
                linea = linea + "[" + mapa[f][c] + "] "
        print(linea)
    print("Energia:", energia, "Puntos:", puntos, "Aliados:", aliados)

    mov = input("Movimiento: ")

    if mov == "w":
        fila = fila - 1
    elif mov == "s":
        fila = fila + 1
    elif mov == "a":
        col = col - 1
    elif mov == "d":
        col = col + 1

    energia = energia - 1

    celda = mapa[fila][col]

    if celda == "B":
        print("Beacon! Te llego un aviso, +40 puntos")
        puntos = puntos + 40
    elif celda == "C":
        print("Espacio de colaboracion, se une un aliado")
        aliados = aliados + 1
        puntos = puntos + 30
    elif celda == "R":
        print("Ruido de chats, pierdes energia")
        energia = energia - random.randint(2, 3)
    elif celda == "M":
        if puntos >= 100 and aliados >= 2:
            print("GANASTE!")
            break
        else:
            print("Todavia no cumples los requisitos")

if energia <= 0:
    print("Te quedaste sin energia. Perdiste")

# ==============================================================================
# BITACORA - QUE OCURRIO CON ESTA VERSION (v0.1)
# ------------------------------------------------------------------------------
# - Al probarlo, si escribia "W" en mayuscula no se movia el jugador, pero igual
#   se gastaba 1 de energia (solo se aceptaban letras minusculas).
# - Al moverme hacia abajo o a la derecha en el borde del mapa el programa se
#   cerraba con "IndexError: list index out of range".
# - Al moverme hacia arriba o a la izquierda en el borde NO marcaba error: Python
#   acepta indices negativos, asi que el jugador "aparecia" del lado contrario
#   del mapa (fila -1 = ultima fila). Tardé en entender por qué pasaba.
# - Los Beacons y los espacios de colaboracion nunca se vaciaban, entonces se
#   podia ir y venir de la misma casilla B para juntar puntos infinitos.
# - Los aliados eran solo un numero, sin nombre ni carrera, y el juego no tenia
#   contexto ni reglas visibles para quien lo juega.
# CONCLUSION: funciona para probar la idea, pero hay que separarlo en funciones,
# validar las entradas y revisar los limites del mapa antes de seguir.
# ==============================================================================
