#Nombre Osvaldo Yahir 
#Codigo 223038226
#28 de Noviembre 2026
"""
Talkeo! Mision Campus - version 0.5 (release candidate)
Programacion I (V2213) - CUGDL
Cambios respecto a v0.4: eventos de Beacon aleatorios, bandera de victoria,
pantalla final, jugar varias partidas con main().
"""

import random
import time


def mostrar_portada_y_reglas():
    print("=" * 60)
    print("   TALKEO! - Tu gente, tus espacios, tu campus (CUGDL)")
    print("=" * 60)
    print("REGLAS:")
    print(" 1. Muevete por el campus 4x4 con W/A/S/D (Q para salir).")
    print(" 2. Cada movimiento cuesta 1 de energia (inicias con 14).")
    print(" 3. [B] Beacon IoT  [C] Colaboracion  [R] Ruido  [M] Meta")
    print(" 4. GANAS: llegas a [M] con 100 puntos y 2 aliados distintos.")
    print(" 5. PIERDES: si tu energia llega a 0.")
    print("=" * 60)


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
        if dato == "":
            print("  [!] Entrada vacia.")
            continue
        if not dato.isdigit():
            print("  [!] Debes escribir un numero entero valido.")
            continue
        numero = int(dato)
        if numero < minimo or numero > maximo:
            print("  [!] Fuera de rango, escribe entre", minimo, "y", maximo)
            continue
        return numero


def crear_mapa_campus():
    mapa = [
        ["P", ".", "B", "C"],
        [".", "R", ".", "B"],
        ["C", ".", "R", "."],
        ["B", ".", "C", "M"]
    ]
    return mapa


def mostrar_dashboard_consola(mapa, pos_fila, pos_col, energia, puntaje, equipo, avisos):
    print("\n" + "=" * 60)
    print("  TALKEO! DASHBOARD EN VIVO | CUGDL")
    print("-" * 60)
    print(f"  Energia: {energia} | Impacto: {puntaje} | Avisos IA: {avisos}")
    print(f"  Aliados: {len(equipo)}/2 min.")
    for f in range(len(mapa)):
        fila_visual = "    "
        for c in range(len(mapa[f])):
            if f == pos_fila and c == pos_col:
                fila_visual += "[TU] "
            else:
                fila_visual += f"[ {mapa[f][c]}] "
        print(fila_visual)
    print("-" * 60)
    if len(equipo) == 0:
        print("  Aun no tienes aliados.")
    else:
        for idx, miembro in enumerate(equipo, start=1):
            print(f"    {idx}. {miembro}")
    print("=" * 60)


def activar_beacon_iot(puntaje, energia, avisos):
    eventos = [
        {
            "zona": "Edificio Principal - Pasillo Norte",
            "aviso": "Convocatoria Bootcamp de Innovacion CUGDL 2026",
            "pregunta": "Que etiqueta de IA debe asignar Talkeo!?",
            "opciones": ["1) Convocatorias y Emprendimiento", "2) Tramites SIIAU", "3) Objetos Perdidos"],
            "correcta": 1
        },
        {
            "zona": "Laboratorio de Creatividad Digital",
            "aviso": "Taller de Prototipado UX/UI y Figma Mobile First",
            "pregunta": "A que perfil debe priorizar este aviso?",
            "opciones": ["1) Solo egresados", "2) Creatividad Digital e Ingenieria", "3) Ninguno (Spam)"],
            "correcta": 2
        },
        {
            "zona": "Explanada Central CUGDL",
            "aviso": "Hackathon Interdisciplinario: Soluciones Inteligentes",
            "pregunta": "Cual es la accion recomendada?",
            "opciones": ["1) Ignorar mensaje", "2) Borrar cuenta", "3) Compartir en Espacio de Colaboracion"],
            "correcta": 3
        }
    ]

    evento = random.choice(eventos)
    print("\n  >>> [ALERTA BEACON IoT] <<<")
    time.sleep(0.5)
    print(f"  Ubicacion: {evento['zona']}")
    print(f"  Notificacion: '{evento['aviso']}'")
    print(f"  Reto IA: {evento['pregunta']}")
    for opcion in evento["opciones"]:
        print("   ", opcion)

    eleccion = leer_numero_rango("  Selecciona (1-3): ", 1, 3)
    if eleccion == evento["correcta"]:
        print("  [+] Correcto! +35 pts y +1 de Energia.")
        puntaje += 35
        energia += 1
        avisos += 1
    else:
        print("  [-] Clasificacion imprecisa. +10 pts y -1 de Energia.")
        puntaje += 10
        energia -= 1
    return puntaje, energia, avisos


def activar_espacio_colaboracion(equipo, puntaje):
    candidatos = [
        "Lic. en Inteligencia Artificial (Especialista en Algoritmos)",
        "Lic. en Ciberseguridad (Validacion @alumnos.udg.mx)",
        "Ing. en Desarrollo de Software (Arquitectura Cloud)",
        "Lic. en Diseno y Arte Digital (Interfaz Mobile First)"
    ]
    print("\n  >>> [ESPACIO DE COLABORACION] <<<")
    for i, cand in enumerate(candidatos, start=1):
        print(f"    {i}. {cand}")

    seleccion = leer_numero_rango("  A quien invitas? (1-4): ", 1, len(candidatos))
    elegido = candidatos[seleccion - 1]

    if elegido in equipo:
        print(f"  [!] {elegido} ya esta en tu equipo. +15 pts por sinergia.")
        puntaje += 15
    else:
        equipo.append(elegido)
        puntaje += 30
        print(f"  [+] Se unio: {elegido} (+30 pts)")
    return equipo, puntaje


def jugar_partida():
    mapa = crear_mapa_campus()
    fila_jugador = 0
    col_jugador = 0
    energia = 14
    puntaje = 20
    avisos = 0
    equipo = []
    partida_activa = True
    victoria = False

    while partida_activa and energia > 0:
        mostrar_dashboard_consola(mapa, fila_jugador, col_jugador, energia, puntaje, equipo, avisos)
        movimiento = leer_opcion_valida("  Movimiento (W/A/S/D/Q): ", ["W", "A", "S", "D", "Q"])

        if movimiento == "Q":
            print("\n  Cerraste sesion.")
            break

        nueva_fila = fila_jugador
        nueva_col = col_jugador
        if movimiento == "W":
            nueva_fila -= 1
        elif movimiento == "S":
            nueva_fila += 1
        elif movimiento == "A":
            nueva_col -= 1
        elif movimiento == "D":
            nueva_col += 1

        if nueva_fila < 0 or nueva_fila >= 4 or nueva_col < 0 or nueva_col >= 4:
            print("\n  [!] Limite del campus alcanzado.")
            continue

        fila_jugador = nueva_fila
        col_jugador = nueva_col
        energia -= 1

        casilla = mapa[fila_jugador][col_jugador]
        if casilla == "B":
            puntaje, energia, avisos = activar_beacon_iot(puntaje, energia, avisos)
            mapa[fila_jugador][col_jugador] = "."
        elif casilla == "C":
            equipo, puntaje = activar_espacio_colaboracion(equipo, puntaje)
            mapa[fila_jugador][col_jugador] = "."
        elif casilla == "R":
            perdida = random.randint(2, 3)
            energia -= perdida
            print(f"\n  >>> [RUIDO DE CHATS] Pierdes {perdida} de Energia.")
            mapa[fila_jugador][col_jugador] = "."
        elif casilla == "M":
            print("\n  >>> [LLEGASTE AL AUDITORIO BOOTCAMP (META)] <<<")
            if puntaje >= 100 and len(equipo) >= 2:
                victoria = True
                partida_activa = False
            else:
                print(f"  [!] Impacto: {puntaje}/100 | Aliados: {len(equipo)}/2")
                print("  Sigue explorando antes de quedarte sin energia.")

    print("\n" + "=" * 60)
    if victoria:
        print("  VICTORIA EN EL CUGDL! MISION TALKEO! COMPLETADA")
    else:
        print("  FIN DE LA PARTIDA")
    print(f"  RESUMEN -> Impacto: {puntaje} | Avisos IA: {avisos} | Equipo: {len(equipo)}")
    print("=" * 60)


def main():
    mostrar_portada_y_reglas()
    jugar_de_nuevo = True
    while jugar_de_nuevo:
        jugar_partida()
        respuesta = leer_opcion_valida("\nVolver a jugar? (S/N): ", ["S", "N"])
        if respuesta == "N":
            jugar_de_nuevo = False
    print("\nGracias por usar Talkeo!")


if __name__ == "__main__":
    main()

# ==============================================================================
# BITACORA - QUE OCURRIO CON ESTA VERSION (v0.5)
# ------------------------------------------------------------------------------
# - Se arreglo el mensaje incorrecto al salir con Q: ahora el desenlace depende
#   de la variable "victoria" y no siempre dice que se acabo la energia.
# - Se agregaron 3 eventos de Beacon en una lista de diccionarios y se elige uno
#   con random.choice(), asi cada partida cambia. Tambien se agrego un contador
#   de avisos filtrados con IA.
# - Se agrego la funcion main(), la pantalla final con resumen y la opcion de
#   volver a jugar sin reiniciar el programa. Se agrego la portada con reglas.
# - Pruebas: gane, pierdo por energia, salgo con Q y escribo entradas invalidas.
#   Todo funciona, pero se encontraron detalles por pulir:
#     * La casilla inicial sigue viendose como [ P] cuando el jugador se aleja.
#     * Falta el encabezado con integrantes y descripcion del proyecto.
#     * Casi no hay comentarios ni docstrings que expliquen las funciones, y
#       faltan comentarios sobre el uso de ciclos anidados, listas y operadores.
#     * El mensaje de derrota/salida es el mismo para los dos casos.
# SIGUIENTE PASO: version final con documentacion completa (docstrings), pulir
# textos y la pantalla final, y ocultar la "P" del mapa.
# ==============================================================================
