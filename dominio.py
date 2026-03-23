# ============================================================
#  dominio.py
#  Contiene todas las entidades del juego:
#    - Jugador (clase base abstracta)
#    - JugadorHumano
#    - JugadorBot
#    - JugadorStrategico
#    - Tablero
# ============================================================

# Importamos las herramientas para crear clases abstractas
from abc import ABC, abstractmethod
import random


# ============================================================
#  CLASE BASE: Jugador
#  Es abstracta — no se puede instanciar directamente.
#  Define el "contrato" que todo jugador debe cumplir.
# ============================================================

class Jugador(ABC):

    def __init__(self, nombre, simbolo):
        # El guión bajo (_) indica que estos atributos son privados.
        # Nadie debería modificarlos desde afuera — solo la clase los maneja.
        self._nombre  = nombre
        self._simbolo = simbolo

    # ---------------------------------------------------------
    #  Método abstracto: cada clase hija DEBE implementarlo.
    #  El Game Loop llama siempre a este método sin importar
    #  qué tipo de jugador sea. Eso es polimorfismo.
    # ---------------------------------------------------------
    @abstractmethod
    def hacer_jugada(self, tablero):
        pass

    # ---------------------------------------------------------
    #  Getters: la única forma de leer los atributos privados
    #  desde afuera de la clase.
    # ---------------------------------------------------------
    def get_nombre(self):
        return self._nombre

    def get_simbolo(self):
        return self._simbolo


# ============================================================
#  CLASE HIJA: JugadorHumano
#  Hereda de Jugador.
#  Su hacer_jugada() le pide al usuario que escriba una posición.
# ============================================================

class JugadorHumano(Jugador):

    def __init__(self, nombre, simbolo):
        # Llamamos al constructor del padre para que guarde nombre y símbolo
        super().__init__(nombre, simbolo)

    def hacer_jugada(self, tablero):
        # Le pedimos al jugador humano que elija una posición
        # La posición es un número del 1 al 9
        jugada_valida = False

        while not jugada_valida:

            entrada = input(f"\n  {self._nombre} ({self._simbolo}), elegí una posición (1-9): ")

            # Verificamos que lo que escribió sea un número
            if not entrada.isdigit():
                print("  Por favor escribí un número entre 1 y 9.")
                continue

            posicion = int(entrada)

            # Verificamos que el número esté en el rango correcto
            if posicion < 1 or posicion > 9:
                print("  El número debe estar entre 1 y 9.")
                continue

            # Verificamos que esa celda esté libre en el tablero
            if not tablero.celda_libre(posicion):
                print("  Esa posición ya está ocupada. Elegí otra.")
                continue

            # Si llegamos acá, la jugada es válida
            jugada_valida = True

        # Le decimos al tablero que registre el movimiento
        tablero.hacer_movimiento(posicion, self._simbolo)


# ============================================================
#  CLASE HIJA: JugadorBot
#  Hereda de Jugador.
#  Su hacer_jugada() elige una celda libre al azar.
#  No pide input — juega solo.
# ============================================================

class JugadorBot(Jugador):

    def __init__(self, nombre, simbolo):
        super().__init__(nombre, simbolo)

    def hacer_jugada(self, tablero):
        print(f"\n  {self._nombre} ({self._simbolo}) está pensando...")

        # Obtenemos todas las posiciones que están libres
        posiciones_libres = tablero.get_celdas_libres()

        # Elegimos una al azar entre las disponibles
        posicion_elegida = random.choice(posiciones_libres)

        print(f"  {self._nombre} eligió la posición {posicion_elegida}.")

        # Registramos el movimiento en el tablero
        tablero.hacer_movimiento(posicion_elegida, self._simbolo)


# ============================================================
#  CLASE HIJA: JugadorStrategico
#  Hereda de Jugador.
#  Su hacer_jugada() tiene lógica inteligente:
#    1. Intenta ganar si puede hacerlo en este turno
#    2. Si no, bloquea al rival si está a punto de ganar
#    3. Si no hay nada urgente, elige el centro o una esquina
# ============================================================

class JugadorStrategico(Jugador):

    def __init__(self, nombre, simbolo, simbolo_rival):
        super().__init__(nombre, simbolo)
        # Necesita saber cuál es el símbolo del rival para bloquearlo
        self._simbolo_rival = simbolo_rival

    def hacer_jugada(self, tablero):
        print(f"\n  {self._nombre} ({self._simbolo}) analiza el tablero...")

        # Paso 1: ¿Puedo ganar ahora mismo?
        jugada = self._buscar_jugada_ganadora(tablero, self._simbolo)

        if jugada is not None:
            print(f"  {self._nombre} juega para ganar en posición {jugada}.")
            tablero.hacer_movimiento(jugada, self._simbolo)
            return

        # Paso 2: ¿El rival puede ganar en su próximo turno? Hay que bloquearlo.
        jugada = self._buscar_jugada_ganadora(tablero, self._simbolo_rival)

        if jugada is not None:
            print(f"  {self._nombre} bloquea al rival en posición {jugada}.")
            tablero.hacer_movimiento(jugada, self._simbolo)
            return

        # Paso 3: Si el centro está libre, es la mejor posición estratégica
        if tablero.celda_libre(5):
            print(f"  {self._nombre} toma el centro.")
            tablero.hacer_movimiento(5, self._simbolo)
            return

        # Paso 4: Si no, elegir una esquina libre
        esquinas = [1, 3, 7, 9]
        esquinas_libres = [e for e in esquinas if tablero.celda_libre(e)]

        if esquinas_libres:
            jugada = random.choice(esquinas_libres)
            print(f"  {self._nombre} toma una esquina en posición {jugada}.")
            tablero.hacer_movimiento(jugada, self._simbolo)
            return

        # Paso 5: Si no hay esquinas, cualquier celda libre
        posicion_elegida = random.choice(tablero.get_celdas_libres())
        print(f"  {self._nombre} juega en posición {posicion_elegida}.")
        tablero.hacer_movimiento(posicion_elegida, self._simbolo)

    def _buscar_jugada_ganadora(self, tablero, simbolo):
        """
        Prueba cada celda libre y verifica si poner el símbolo ahí
        genera una victoria. Devuelve la posición si la encuentra,
        o None si no hay jugada ganadora disponible.
        """
        for posicion in tablero.get_celdas_libres():

            # Simulamos la jugada temporalmente
            tablero.hacer_movimiento(posicion, simbolo)

            # Comprobamos si esa jugada gana
            gana = tablero.hay_ganador()

            # Deshacemos la jugada — era solo una prueba
            tablero.deshacer_movimiento(posicion)

            if gana:
                return posicion

        # No encontramos ninguna jugada ganadora
        return None


# ============================================================
#  CLASE: Tablero
#  Encapsula el estado del juego.
#  Nadie puede tocar _celdas directamente desde afuera —
#  todos los cambios pasan por los métodos de esta clase.
# ============================================================

class Tablero:

    def __init__(self):
        # El tablero tiene 9 celdas numeradas del 1 al 9.
        # Usamos un diccionario: clave = posición, valor = símbolo o None si está libre.
        # El índice 0 no se usa — así la posición 1 es la celda 1 (más intuitivo).
        self._celdas = {
            1: None, 2: None, 3: None,
            4: None, 5: None, 6: None,
            7: None, 8: None, 9: None
        }

        # Todas las combinaciones posibles para ganar
        self._combinaciones_ganadoras = [
            [1, 2, 3],  # fila superior
            [4, 5, 6],  # fila del medio
            [7, 8, 9],  # fila inferior
            [1, 4, 7],  # columna izquierda
            [2, 5, 8],  # columna del medio
            [3, 6, 9],  # columna derecha
            [1, 5, 9],  # diagonal principal
            [3, 5, 7],  # diagonal secundaria
        ]

    def hacer_movimiento(self, posicion, simbolo):
        """Registra el símbolo del jugador en la posición indicada."""
        self._celdas[posicion] = simbolo

    def deshacer_movimiento(self, posicion):
        """Borra el símbolo de una celda — usado por JugadorStrategico para simular jugadas."""
        self._celdas[posicion] = None

    def celda_libre(self, posicion):
        """Devuelve True si la celda está vacía, False si ya tiene un símbolo."""
        return self._celdas[posicion] is None

    def get_celdas_libres(self):
        """Devuelve una lista con las posiciones que todavía están libres."""
        libres = []

        for posicion, contenido in self._celdas.items():
            if contenido is None:
                libres.append(posicion)

        return libres

    def hay_ganador(self):
        """
        Revisa todas las combinaciones ganadoras.
        Devuelve True si alguna está completa con el mismo símbolo.
        """
        for combinacion in self._combinaciones_ganadoras:

            posicion_a = combinacion[0]
            posicion_b = combinacion[1]
            posicion_c = combinacion[2]

            simbolo_a = self._celdas[posicion_a]
            simbolo_b = self._celdas[posicion_b]
            simbolo_c = self._celdas[posicion_c]

            # Si las tres celdas tienen el mismo símbolo (y no son None), hay ganador
            if simbolo_a is not None and simbolo_a == simbolo_b == simbolo_c:
                return True

        return False

    def hay_empate(self):
        """Devuelve True si no quedan celdas libres y no hay ganador."""
        no_quedan_celdas = len(self.get_celdas_libres()) == 0
        nadie_gano       = not self.hay_ganador()

        return no_quedan_celdas and nadie_gano

    def mostrar(self):
        """Imprime el tablero en la consola con formato visual."""

        def celda(pos):
            # Si la celda tiene símbolo lo muestra, si no muestra el número de posición
            if self._celdas[pos] is not None:
                return f" {self._celdas[pos]} "
            else:
                return f" {pos} "

        print()
        print("  " + celda(1) + "|" + celda(2) + "|" + celda(3))
        print("  -----------")
        print("  " + celda(4) + "|" + celda(5) + "|" + celda(6))
        print("  -----------")
        print("  " + celda(7) + "|" + celda(8) + "|" + celda(9))
        print()

    def resetear(self):
        """Limpia todas las celdas para empezar una partida nueva."""
        for posicion in self._celdas:
            self._celdas[posicion] = None
