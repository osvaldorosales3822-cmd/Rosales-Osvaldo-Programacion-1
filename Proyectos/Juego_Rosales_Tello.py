"""
================================================================================
Nombre del juego: Talkeo! Misión Campus CUGDL (Simulador Interactivo en Consola)
Integrantes:
    1. [Rosales Tello Osvaldo] - Código: [223038226]
Fecha: 29 de noviembre de 2026
Asignatura: Programación I (V2213) - Licenciatura en Creatividad Digital (CUGDL)
Descripción:
    Videojuego interactivo de exploración y toma de decisiones basado en la
    plataforma "Talkeo!". El jugador recorre el mapa del campus CUGDL (matriz),
    interactúa con Beacons IoT de proximidad, filtra avisos con IA y forma
    equipos colaborativos (lista) para ganar puntos de impacto comunitario antes
    de quedarse sin batería/energía académica.
================================================================================
"""

import random  # Para elegir eventos y pérdidas de energía al azar
import time    # Para pausas cortas (efecto dramático en las alertas)

def mostrar_portada_y_reglas():
    """
    Muestra el logotipo ASCII de Talkeo!, la bienvenida y las reglas claras
    del juego, explicando cómo ganar y cómo perder.
    """
    # Banner superior y logo en ASCII (cadena cruda r""" para respetar las diagonales)
    print("=" * 68)
    print(r"""
      _____   _    _     _  __ _____  ___  _ 
     |_   _| / \  | |   | |/ /| ____|/ _ \| |
       | |  / _ \ | |   | ' / |  _| | | | | |
       | | / ___ \| |___| . \ | |___| |_| |_|
       |_|/_/   \_\_____|_|\_\|_____|\___/(_)
        Tu gente, tus espacios, tu campus (CUGDL)
    """)
    print("=" * 68)
    # Bienvenida y contexto de la historia
    print("BIENVENIDO AL DASHBOARD INTERACTIVO DE TALKEO! (MODO MISIÓN CAMPUS)")
    print("-" * 68)
    print("CONTEXTO:")
    print("  El ruido de chats dispersos y avisos perdidos amenaza al CUGDL.")
    print("  Como embajador de Creatividad Digital, usarás el Dashboard de Talkeo!")
    print("  para conectar a la comunidad mediante Beacons IoT, IA y Colaboración.\n")
    # Reglas: controles, casillas del mapa y condiciones de victoria/derrota
    print("REGLAS DEL JUEGO:")
    print("  1. Explora el mapa del campus CUGDL (Matriz 4x4) moviéndote con W/A/S/D.")
    print("  2. Cada movimiento consume 1 punto de Energía/Batería (inicias con 14).")
    print("  3. En el mapa encontrarás:")
    print("     [B] Beacon IoT: Alerta de proximidad con reto de IA/Avisos.")
    print("     [C] Espacio Colaborativo: Une talento de otras carreras a tu equipo.")
    print("     [R] Ruido de Chats: Trampa de desinformación que resta energía.")
    print("     [M] Meta / Auditorio Bootcamp: Presenta tu proyecto final.")
    print("  4. CÓMO GANAR: Llega a la Meta [M] con al menos 100 puntos de Impacto")
    print("     y mínimo 2 aliados en tu Espacio de Colaboración.")
    print("  5. CÓMO PERDER: Si tu Energía llega a 0 antes de cumplir la misión.\n")
    print("=" * 68)

def leer_opcion_valida(mensaje, opciones_validas):
    """
    Solicita una entrada al usuario y valida que no esté vacía y que pertenezca
    a las opciones permitidas, evitando que el programa se cierre por errores.

    Parámetros:
        mensaje (str): Texto que se muestra en consola al pedir el dato.
        opciones_validas (list): Lista de cadenas válidas (en mayúsculas).

    Retorna:
        str: La opción validada en mayúsculas.
    """
    # Se repite hasta que el usuario escriba algo válido
    while True:
        # strip() quita espacios y upper() permite escribir en minúsculas
        entrada = input(mensaje).strip().upper()
        # Rechaza entradas vacías
        if entrada == "":
            print("  [!] Error: No puedes dejar el campo vacío. Intenta de nuevo.")
            continue
        # Rechaza opciones que no estén en la lista permitida
        if entrada not in opciones_validas:
            print(f"  [!] Opción no válida. Elige entre: {', '.join(opciones_validas)}")
            continue
        # Si pasó ambas validaciones, se devuelve la opción
        return entrada

def leer_numero_rango(mensaje, minimo, maximo):
    """
    Solicita un número entero al usuario y valida con .isdigit() que sea
    numérico y esté dentro del rango [minimo, maximo].

    Parámetros:
        mensaje (str): Texto descriptivo para el usuario.
        minimo (int): Valor entero mínimo aceptado.
        maximo (int): Valor entero máximo aceptado.

    Retorna:
        int: Número entero validado dentro del rango.
    """
    while True:
        dato = input(mensaje).strip()
        # Valida que no esté vacío
        if dato == "":
            print("  [!] Error: Entrada vacía. Ingresa un número.")
            continue
        # isdigit() asegura que solo haya dígitos (sin letras, signos ni decimales)
        if not dato.isdigit():
            print("  [!] Error: Debes escribir un número entero válido (sin letras ni símbolos).")
            continue
        # Convierte a entero y revisa que esté dentro del rango
        numero = int(dato)
        if numero < minimo or numero > maximo:
            print(f"  [!] Fuera de rango. Escribe un número entre {minimo} y {maximo}.")
            continue
        return numero

def crear_mapa_campus():
    """
    Construye y retorna la matriz 4x4 que representa el mapa del campus CUGDL,
    distribuyendo Beacons IoT ('B'), Espacios Colaborativos ('C'), Trampas de
    Ruido ('R') y la Meta ('M').

    Retorna:
        list: Matriz (lista de listas de 4x4) con los elementos del campus.
    """
    # Matriz base 4x4: '.' representa pasillo libre del campus
    # 'P' es el punto de partida del jugador (esquina superior izquierda)
    mapa = [
        ["P", ".", "B", "C"],
        [".", "R", ".", "B"],
        ["C", ".", "R", "."],
        ["B", ".", "C", "M"]
    ]
    return mapa

def mostrar_dashboard_consola(mapa, pos_fila, pos_col, energia, puntaje, equipo, avisos_filtrados):
    """
    Renderiza en consola el estado actual del Dashboard de Talkeo! y recorre
    la matriz del campus mediante ciclos anidados para dibujar la ubicación del jugador.

    Parámetros:
        mapa (list): Matriz 4x4 del campus CUGDL.
        pos_fila (int): Fila actual del jugador.
        pos_col (int): Columna actual del jugador.
        energia (int): Puntos de energía/batería restantes.
        puntaje (int): Puntos de impacto comunitario acumulados.
        equipo (list): Lista de aliados reclutados en espacios colaborativos.
        avisos_filtrados (int): Contador de convocatorias rescatadas con IA.
    """
    # Encabezado con las estadísticas actuales del jugador
    print("\n" + "=" * 68)
    print("  TALKEO! DASHBOARD EN VIVO  |  CUGDL - CREATIVIDAD DIGITAL")
    print("-" * 68)
    print(f"  Batería/Energía: {energia} pts   |   Impacto Comunitario: {puntaje} pts")
    print(f"  Avisos IA Filtrados: {avisos_filtrados}    |   Aliados en Equipo: {len(equipo)}/2 mín.")
    print("-" * 68)
    print("  MAPA DE PROXIMIDAD IoT (CAMPUS CUGDL):")

    # Recorrido de la matriz con ciclos anidados (for dentro de for)
    for f in range(len(mapa)):          # Recorre cada fila
        fila_visual = "    "
        for c in range(len(mapa[f])):   # Recorre cada columna de la fila
            if f == pos_fila and c == pos_col:
                # Si la celda es la del jugador, se dibuja [TÚ]
                fila_visual += "[TÚ] "
            else:
                celda = mapa[f][c]
                if celda == "P":
                    # El punto de partida se muestra como pasillo vacío
                    fila_visual += "[ .] "
                else:
                    fila_visual += f"[ {celda}] "
        print(fila_visual)  # Imprime la fila ya armada

    print("-" * 68)
    # Sección del equipo reclutado
    print("  ESPACIO DE COLABORACIÓN (EQUIPO ACTUAL):")
    if len(equipo) == 0:
        print("    -> Aún no has sumado compañeros de otras licenciaturas.")
    else:
        # Recorrido de la lista de equipo usando ciclo for
        # enumerate(start=1) numera los miembros desde 1
        for idx, miembro in enumerate(equipo, start=1):
            print(f"    {idx}. {miembro}")
    print("=" * 68)

def activar_beacon_iot(puntaje, energia, avisos_filtrados):
    """
    Simula una notificación push de proximidad de un Beacon Bluetooth en el CUGDL.
    El jugador debe filtrar un aviso usando la IA de Talkeo! para ganar puntos.

    Parámetros:
        puntaje (int): Puntaje actual del jugador.
        energia (int): Energía actual del jugador.
        avisos_filtrados (int): Contador de avisos filtrados.

    Retorna:
        tuple: (nuevo_puntaje, nueva_energia, nuevos_avisos_filtrados)
    """
    # Lista de diccionarios: cada uno es un reto con zona, aviso, pregunta,
    # opciones y el número de la respuesta correcta
    eventos_beacon = [
        {
            "zona": "Edificio Principal - Pasillo Norte",
            "aviso": "Convocatoria Bootcamp de Innovación CUGDL 2026",
            "pregunta": "¿Qué etiqueta de IA debe asignar Talkeo! a este aviso?",
            "opciones": ["1) Convocatorias y Emprendimiento", "2) Trámites SIIAU", "3) Objetos Perdidos"],
            "correcta": 1
        },
        {
            "zona": "Laboratorio de Creatividad Digital",
            "aviso": "Taller de Prototipado UX/UI y Figma Mobile First",
            "pregunta": "¿A qué perfil estudiantil debe priorizar este aviso?",
            "opciones": ["1) Solo egresados", "2) Creatividad Digital e Ingeniería", "3) Ninguno (Spam)"],
            "correcta": 2
        },
        {
            "zona": "Explanada Central CUGDL",
            "aviso": "Hackathon Interdisciplinario: Soluciones Inteligentes",
            "pregunta": "¿Cuál es la acción recomendada en el Dashboard de Talkeo!?",
            "opciones": ["1) Ignorar mensaje", "2) Borrar cuenta", "3) Compartir en Espacio de Colaboración"],
            "correcta": 3
        }
    ]

    # Se elige un reto al azar y se muestra la alerta con su información
    evento = random.choice(eventos_beacon)
    print("\n  >>> [ALERTA BEACON IoT DETECTADA A MENOS DE 10 METROS] <<<")
    time.sleep(0.5)  # Pausa breve para dar efecto de "notificación"
    print(f"  Ubicación: {evento['zona']}")
    print(f"  Notificación Push: '{evento['aviso']}'")
    print(f"  Reto IA: {evento['pregunta']}")

    # Muestra las opciones de respuesta
    for opcion in evento["opciones"]:
        print(f"    {opcion}")

    # Pide la respuesta validando que sea un número entre 1 y 3
    eleccion = leer_numero_rango("  Selecciona la opción correcta (1-3): ", 1, 3)

    # Acierto: más puntos, +1 energía y suma al contador de avisos
    if eleccion == evento["correcta"]:
        print("  [+] ¡Excelente! El algoritmo de Talkeo! filtró el aviso con 95% de precisión.")
        print("      Ganas +35 pts de Impacto Comunitario y +1 de Energía por optimización.")
        puntaje += 35
        energia += 1
        avisos_filtrados += 1
    # Error: pocos puntos y se pierde 1 de energía
    else:
        print("  [-] Clasificación imprecisa. El aviso se perdió entre chats dispersos.")
        print("      Ganas solo +10 pts de Impacto y pierdes 1 de Energía.")
        puntaje += 10
        energia -= 1

    # Devuelve los valores actualizados (las variables numéricas no se modifican "por fuera")
    return puntaje, energia, avisos_filtrados

def activar_espacio_colaboracion(equipo, puntaje):
    """
    Permite reclutar a un estudiante de otra licenciatura del CUGDL para fortalecer
    el proyecto en los Espacios de Colaboración de Talkeo!.

    Parámetros:
        equipo (list): Lista actual de miembros del equipo.
        puntaje (int): Puntaje actual del jugador.

    Retorna:
        tuple: (equipo_actualizado, nuevo_puntaje)
    """
    # Candidatos disponibles para reclutar
    candidatos = [
        "Lic. en Inteligencia Artificial (Especialista en Algoritmos)",
        "Lic. en Ciberseguridad (Validación @alumnos.udg.mx)",
        "Ing. en Desarrollo de Software (Arquitectura Cloud)",
        "Lic. en Diseño y Arte Digital (Interfaz Mobile First)"
    ]

    print("\n  >>> [ESPACIO DE COLABORACIÓN MULTIDISCIPLINARIA] <<<")
    print("  Estudiantes disponibles en el CUGDL para unirse a tu proyecto:")

    # Lista numerada de candidatos
    for i, cand in enumerate(candidatos, start=1):
        print(f"    {i}. {cand}")

    # El jugador elige un número; se resta 1 para obtener el índice de la lista
    seleccion = leer_numero_rango("  Elige a quién invitar a tu equipo (1-4): ", 1, len(candidatos))
    elegido = candidatos[seleccion - 1]

    # Si ya estaba en el equipo, solo da un bono menor por "sinergia"
    if elegido in equipo:
        print(f"  [!] {elegido} ya forma parte de tu equipo. Ganas +15 pts por sinergia.")
        puntaje += 15
    # Si es nuevo, se agrega al equipo y da el bono completo
    else:
        equipo.append(elegido)
        puntaje += 30
        print(f"  [+] ¡Integración exitosa! Se unió: {elegido}")
        print("      Ganas +30 pts de Impacto Comunitario.")

    return equipo, puntaje

def jugar_partida():
    """
    Controla el ciclo principal (while) de una partida completa de Talkeo!,
    gestionando movimientos, eventos en la matriz, condiciones de victoria/derrota
    y uso de break/continue.
    """
    # --- Estado inicial de la partida ---
    mapa = crear_mapa_campus()   # Mapa nuevo en cada partida
    fila_jugador = 0             # Posición inicial (esquina superior izquierda)
    col_jugador = 0
    energia = 14                 # Movimientos disponibles
    puntaje = 20                 # Puntos de impacto iniciales
    avisos_filtrados = 0         # Retos de IA acertados
    equipo = []                  # Aliados reclutados
    partida_activa = True        # Bandera para controlar el ciclo
    victoria = False             # Indica si el jugador ganó

    # Ciclo principal: continúa mientras la partida esté activa y quede energía
    while partida_activa and energia > 0:
        # Dibuja el estado actual (stats, mapa y equipo)
        mostrar_dashboard_consola(
            mapa, fila_jugador, col_jugador, energia, puntaje, equipo, avisos_filtrados
        )

        # Pide el movimiento (solo acepta W, A, S, D o Q)
        print("  Controles: [W] Arriba | [S] Abajo | [A] Izquierda | [D] Derecha | [Q] Salir")
        movimiento = leer_opcion_valida("  Ingresa tu movimiento: ", ["W", "A", "S", "D", "Q"])

        # Q termina la partida de inmediato
        if movimiento == "Q":
            print("\n  Has cerrado sesión en el Dashboard de Talkeo!.")
            break

        # Se calcula la posición destino sin mover aún al jugador
        nueva_fila = fila_jugador
        nueva_col = col_jugador

        if movimiento == "W":      # Arriba: resta fila
            nueva_fila -= 1
        elif movimiento == "S":    # Abajo: suma fila
            nueva_fila += 1
        elif movimiento == "A":    # Izquierda: resta columna
            nueva_col -= 1
        elif movimiento == "D":    # Derecha: suma columna
            nueva_col += 1

        # Validar límites de la matriz 4x4 usando operadores lógicos (or)
        # Si se sale del mapa, no se mueve ni gasta energía
        if nueva_fila < 0 or nueva_fila >= 4 or nueva_col < 0 or nueva_col >= 4:
            print("\n  [!] Límite del campus CUGDL alcanzado. No puedes salir del perímetro.")
            continue

        # Movimiento válido: se actualiza la posición y se gasta 1 de energía
        fila_jugador = nueva_fila
        col_jugador = nueva_col
        energia -= 1

        # Se revisa qué hay en la casilla a la que llegó el jugador
        casilla_actual = mapa[fila_jugador][col_jugador]

        if casilla_actual == "B":
            # Beacon: reto de IA. Luego la casilla se vacía para no repetirse
            puntaje, energia, avisos_filtrados = activar_beacon_iot(
                puntaje, energia, avisos_filtrados
            )
            mapa[fila_jugador][col_jugador] = "."
        elif casilla_actual == "C":
            # Espacio colaborativo: reclutar aliado. La casilla se vacía
            equipo, puntaje = activar_espacio_colaboracion(equipo, puntaje)
            mapa[fila_jugador][col_jugador] = "."
        elif casilla_actual == "R":
            # Trampa de ruido: pierde 2 o 3 de energía al azar. La casilla se vacía
            perdida = random.randint(2, 3)
            energia -= perdida
            print("\n  >>> [ALERTA DE SATURACIÓN: RUIDO DE CHATS DISPERSOS] <<<")
            print(f"  Te atrapó una cadena de desinformación en WhatsApp. Pierdes {perdida} de Energía.")
            mapa[fila_jugador][col_jugador] = "."
        elif casilla_actual == "M":
            # Meta: se revisan los requisitos para ganar
            print("\n  >>> [LLEGASTE AL AUDITORIO BOOTCAMP CUGDL (META)] <<<")
            # Condición de victoria usando operadores relacionales y lógicos (and)
            if puntaje >= 100 and len(equipo) >= 2:
                victoria = True
                partida_activa = False  # Termina el ciclo principal
            else:
                # No cumple requisitos: puede seguir explorando
                print("  [!] Aún no cumples los requisitos mínimos para presentar:")
                print(f"      - Impacto requerido: 100 pts (Tienes: {puntaje} pts)")
                print(f"      - Aliados requeridos: 2 (Tienes: {len(equipo)})")
                print("      ¡Sigue explorando el campus antes de quedarte sin energía!")

    # Pantalla de desenlace (Final de la partida)
    print("\n" + "=" * 68)
    if victoria:
        print("  ¡VICTORIA EN EL CUGDL! MISIÓN TALKEO! COMPLETADA CON ÉXITO")
        print("-" * 68)
        print("  Lograste centralizar la comunicación del campus, activar los Beacons")
        print("  IoT y consolidar un equipo multidisciplinario listo para el Bootcamp.")
    else:
        # Derrota: se acabó la energía o el jugador salió con Q
        print("  FIN DE LA PARTIDA - ENERGÍA AGOTADA O SESIÓN INTERRUMPIDA")
        print("-" * 68)
        print("  La dispersión informativa ganó esta ronda. ¡Inténtalo de nuevo y")
        print("  aprovecha mejor los Beacons IoT y Espacios de Colaboración!")

    # Resumen de estadísticas finales
    print("-" * 68)
    print(f"  RESUMEN FINAL -> Impacto: {puntaje} pts | Avisos IA: {avisos_filtrados} | Equipo: {len(equipo)}")
    print("=" * 68)

def main():
    """
    Función principal que organiza el flujo completo del programa, permitiendo
    al usuario jugar múltiples partidas hasta que decida salir.
    """
    mostrar_portada_y_reglas()  # Portada y reglas (solo una vez al inicio)

    # Ciclo de repetición: juega partidas hasta que el usuario diga "N"
    jugar_de_nuevo = True
    while jugar_de_nuevo:
        jugar_partida()
        respuesta = leer_opcion_valida("\n¿Deseas volver a jugar otra partida en Talkeo!? (S/N): ", ["S", "N"])
        if respuesta == "N":
            jugar_de_nuevo = False

    print("\nGracias por usar Talkeo! — Centro Universitario de Guadalajara (UDG).")

# Ejecuta main() solo si el archivo se corre directamente (no al importarlo)
if __name__ == "__main__":
    main()