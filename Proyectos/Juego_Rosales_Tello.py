#"24 de noviembre"

"""
Talkeo! Mision Campus - version 0.2
Programacion I (V2213) - CUGDL
Cambios respecto a v0.1: separado en funciones, mapa 4x4, limites del mapa,
reto de IA en los Beacons y equipo guardado en una lista.
"""

import random


def mostrar_reglas():
    print("=" * 50)
    print("TALKEO! MISION CAMPUS CUGDL")
    print("=" * 50)
    print("Muevete con W/A/S/D. Cada paso cuesta 1 de energia.")
    print("Gana llegando a M con 100 puntos y 2 aliados.")
    print("Pierdes si te quedas sin energia.")


def crear_mapa():
    mapa = [
        ["P", ".", "B", "C"],
        [".", "R", ".", "B"],
        ["C", ".", "R", "."],
        ["B", ".", "C", "M"]
    ]
    return mapa


def mostrar_dashboard(mapa, fila, col, energia, puntos, equipo):
    print("\nEnergia:", energia, "| Puntos:", puntos, "| Aliados:", len(equipo))
    for f in range(len(mapa)):
        linea = ""
        for c in range(len(mapa[f])):
            if f == fila and c == col:
                linea += "[TU] "
            else:
                linea += "[ " + mapa[f][c] + "] "
        print(linea)


def leer_numero(mensaje):
    # pide un numero y lo convierte a entero
    return int(input(mensaje))


def activar_beacon(puntos, energia):
    print("\n>>> BEACON IoT: Convocatoria Bootcamp de Innovacion CUGDL 2026")
    print("Que etiqueta de IA le corresponde?")
    print("1) Convocatorias y Emprendimiento")
    print("2) Tramites SIIAU")
    print("3) Objetos Perdidos")
    resp = leer_numero("Opcion: ")
    if resp == 1:
        print("Correcto! +35 puntos")
        puntos += 35
        energia += 1
    else:
        print("Incorrecto, +10 puntos y -1 de energia")
        puntos += 10
        energia -= 1
    return puntos, energia


def activar_colaboracion(equipo, puntos):
    candidatos = [
        "Lic. en Inteligencia Artificial",
        "Lic. en Ciberseguridad",
        "Ing. en Desarrollo de Software",
        "Lic. en Diseno y Arte Digital"
    ]
    print("\n>>> ESPACIO DE COLABORACION")
    for i in range(len(candidatos)):
        print(i + 1, candidatos[i])
    sel = leer_numero("A quien invitas?: ")
    equipo.append(candidatos[sel - 1])
    puntos += 30
    print("Se unio:", candidatos[sel - 1])
    return equipo, puntos


def jugar():
    mapa = crear_mapa()
    fila = 0
    col = 0
    energia = 14
    puntos = 20
    equipo = []

    while energia > 0:
        mostrar_dashboard(mapa, fila, col, energia, puntos, equipo)
        mov = input("Movimiento (W/A/S/D): ").upper()

        nueva_fila = fila
        nueva_col = col
        if mov == "W":
            nueva_fila -= 1
        elif mov == "S":
            nueva_fila += 1
        elif mov == "A":
            nueva_col -= 1
        elif mov == "D":
            nueva_col += 1

        if nueva_fila < 0 or nueva_fila > 3 or nueva_col < 0 or nueva_col > 3:
            print("Limite del campus, no puedes salir.")
            continue

        fila = nueva_fila
        col = nueva_col
        energia -= 1

        casilla = mapa[fila][col]
        if casilla == "B":
            puntos, energia = activar_beacon(puntos, energia)
        elif casilla == "C":
            equipo, puntos = activar_colaboracion(equipo, puntos)
        elif casilla == "R":
            perdida = random.randint(2, 3)
            energia -= perdida
            print("\n>>> RUIDO DE CHATS: pierdes", perdida, "de energia")
        elif casilla == "M":
            if puntos >= 100 and len(equipo) >= 2:
                print("\nVICTORIA! Mision Talkeo! completada")
                return
            else:
                print("\nAun no cumples los requisitos para presentar.")

    print("\nTe quedaste sin energia. Fin de la partida.")


mostrar_reglas()
jugar()

# ==============================================================================
# BITACORA - QUE OCURRIO CON ESTA VERSION (v0.2)
# ------------------------------------------------------------------------------
# - Ya se corrigio el problema de los bordes: ahora el programa avisa y no deja
#   salir del mapa de 4x4 (ya no hay IndexError ni "teletransporte").
# - Se paso a funciones y el codigo quedo mas ordenado, pero al probarlo si
#   escribia una letra en lugar de un numero en el reto del Beacon el programa
#   se cerraba con "ValueError" (int() no valida nada). Tambien fallaba si
#   escribia 7 en la lista de candidatos (IndexError) o 0 (tomaba el ultimo).
# - Si escribia una tecla distinta de WASD, el turno se gastaba sin moverme.
# - Se podia invitar dos veces a la misma carrera y contaba como 2 aliados,
#   asi que ganar era demasiado facil.
# - Los Beacons y Espacios C seguian sin vaciarse despues de usarlos, por lo que
#   volvia a haber puntos infinitos pasando por la misma casilla.
# - Faltaba una opcion para salir (Q), preguntar si se quiere volver a jugar y
#   un resumen final de la partida.
# CONCLUSION: la estructura ya sirve. Para la version final falta validar toda
# entrada con funciones (leer_opcion_valida y leer_numero_rango con .isdigit()),
# evitar aliados repetidos, limpiar las casillas usadas y agregar varios eventos
# aleatorios de Beacon para que no sea siempre la misma pregunta.
# ==============================================================================
