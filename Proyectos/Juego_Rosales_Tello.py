#Nombre Osvaldo Yahir 
#Codigo 223038226
#27 de Noviembre 2026

"""
Talkeo! Mision Campus - version 0.4
Programacion I (V2213) - CUGDL
Cambios respecto a v0.3: casillas usadas se limpian, aliados sin duplicar,
opcion Q para salir.
"""

import random


def mostrar_reglas():
    print("=" * 50)
    print("TALKEO! MISION CAMPUS CUGDL")
    print("=" * 50)
    print("Muevete con W/A/S/D (Q para salir). Cada paso cuesta 1 de energia.")
    print("Gana llegando a M con 100 puntos y 2 aliados distintos.")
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
    print("\n" + "-" * 50)
    print("Energia:", energia, "| Puntos:", puntos, "| Aliados:", len(equipo), "/ 2")
    for f in range(len(mapa)):
        linea = "  "
        for c in range(len(mapa[f])):
            if f == fila and c == col:
                linea += "[TU] "
            else:
                linea += "[ " + mapa[f][c] + "] "
        print(linea)
    if len(equipo) > 0:
        print("Equipo:")
        for i, m in enumerate(equipo, start=1):
            print("  ", i, m)


def leer_opcion_valida(mensaje, opciones):
    while True:
        entrada = input(mensaje).strip().upper()
        if entrada == "":
            print("  [!] Error: no puedes dejar el campo vacio.")
            continue
        if entrada not in opciones:
            print("  [!] Opcion no valida. Elige entre:", ", ".join(opciones))
            continue
        return entrada


def leer_numero_rango(mensaje, minimo, maximo):
    while True:
        dato = input(mensaje).strip()
        if not dato.isdigit():
            print("  [!] Escribe solo un numero entero.")
            continue
        numero = int(dato)
        if numero < minimo or numero > maximo:
            print("  [!] Fuera de rango, escribe entre", minimo, "y", maximo)
            continue
        return numero


def activar_beacon(puntos, energia):
    print("\n>>> BEACON IoT: Convocatoria Bootcamp de Innovacion CUGDL 2026")
    print("Que etiqueta de IA le corresponde?")
    print("1) Convocatorias y Emprendimiento")
    print("2) Tramites SIIAU")
    print("3) Objetos Perdidos")
    resp = leer_numero_rango("Opcion (1-3): ", 1, 3)
    if resp == 1:
        print("Correcto! +35 puntos y +1 de energia")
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
    sel = leer_numero_rango("A quien invitas? (1-4): ", 1, len(candidatos))
    elegido = candidatos[sel - 1]

    if elegido in equipo:
        print("[!]", elegido, "ya esta en tu equipo. +15 puntos por sinergia")
        puntos += 15
    else:
        equipo.append(elegido)
        puntos += 30
        print("[+] Se unio:", elegido, "(+30 puntos)")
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
        mov = leer_opcion_valida("Movimiento (W/A/S/D/Q): ", ["W", "A", "S", "D", "Q"])

        if mov == "Q":
            break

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
            mapa[fila][col] = "."
        elif casilla == "C":
            equipo, puntos = activar_colaboracion(equipo, puntos)
            mapa[fila][col] = "."
        elif casilla == "R":
            perdida = random.randint(2, 3)
            energia -= perdida
            print("\n>>> RUIDO DE CHATS: pierdes", perdida, "de energia")
            mapa[fila][col] = "."
        elif casilla == "M":
            if puntos >= 100 and len(equipo) >= 2:
                print("\nVICTORIA! Mision Talkeo! completada")
                return
            else:
                print("\nAun no cumples los requisitos para presentar.")
                print("Puntos:", puntos, "/ 100  Aliados:", len(equipo), "/ 2")

    print("\nTe quedaste sin energia. Fin de la partida.")


mostrar_reglas()
jugar()

# ==============================================================================
# BITACORA - QUE OCURRIO CON ESTA VERSION (v0.4)
# ------------------------------------------------------------------------------
# - Ahora las casillas B, C y R se convierten en "." despues de usarlas, asi que
#   ya no se pueden repetir para sacar puntos infinitos.
# - Si se invita a la misma carrera dos veces, ya no cuenta como aliado nuevo
#   (solo da +15). Se usa "in" para revisar la lista del equipo.
# - Se agrego la opcion Q para salir de la partida.
# - ERROR NUEVO: al presionar Q el programa imprime "Te quedaste sin energia",
#   pero el jugador si tenia energia. Es porque el mensaje final se imprime
#   siempre despues del ciclo, sin importar por que termino.
# - Al ganar se usa "return" y se sale de golpe, sin pantalla ni resumen final.
# - Ahora que las casillas se limpian, el mapa tiene pocos eventos y el Beacon
#   siempre hace la misma pregunta; se vuelve repetitivo. Tambien la casilla
#   inicial se sigue viendo como [ P] cuando el jugador ya se movio.
# SIGUIENTE PASO: usar una variable "victoria" para el desenlace, agregar mas
# eventos de Beacon con random, jugar varias partidas y mejorar la portada.
# ==============================================================================
