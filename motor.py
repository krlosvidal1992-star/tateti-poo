# ============================================================
#  motor.py
#  Contiene la clase Game — el motor del juego.
#  Su única responsabilidad es coordinar:
#    - A quién le toca jugar
#    - Cuándo termina la partida
#    - Si se quiere jugar de nuevo
#
#  NO imprime el tablero directamente — eso lo hace consola.py
#  NO tiene lógica de jugadores — eso lo hace dominio.py
# ============================================================

from dominio  import Tablero, JugadorHumano, JugadorBot, JugadorStrategico
from consola  import Consola


# ============================================================
#  CLASE: Game
#  Es el motor central. Crea los jugadores, crea el tablero,
#  y controla el loop turno a turno hasta que alguien gane
#  o haya empate.
# ============================================================

class Game:

    def __init__(self):
        # El tablero se crea vacío al inicio
        self._tablero = Tablero()

        # Los jugadores se asignan después, cuando el usuario elige el modo
        self._jugador_1 = None
        self._jugador_2 = None

        # Guardamos quién es el jugador del turno actual
        self._jugador_actual = None

    # ---------------------------------------------------------
    #  Método público: punto de entrada del juego.
    #  Se llama desde main.py — nada más.
    # ---------------------------------------------------------
    def iniciar(self):
        Consola.mostrar_bienvenida()

        # El juego puede repetirse si el usuario quiere jugar de nuevo
        seguir_jugando = True

        while seguir_jugando:

            # Configuramos los jugadores según el modo elegido
            self._configurar_jugadores()

            # Reseteamos el tablero por si es una partida nueva
            self._tablero.resetear()

            # El jugador 1 siempre empieza primero
            self._jugador_actual = self._jugador_1

            # Corremos el loop principal de la partida
            self._game_loop()

            # Al terminar la partida preguntamos si quieren jugar de nuevo
            seguir_jugando = Consola.preguntar_revancha()

        Consola.mostrar_despedida()

    # ---------------------------------------------------------
    #  Configura los dos jugadores según el modo de juego
    #  elegido por el usuario (humano vs humano, vs bot, etc.)
    # ---------------------------------------------------------
    def _configurar_jugadores(self):
        modo = Consola.elegir_modo()

        if modo == "1":
            # Humano vs Humano
            nombre_1 = Consola.pedir_nombre("Jugador 1")
            nombre_2 = Consola.pedir_nombre("Jugador 2")

            self._jugador_1 = JugadorHumano(nombre_1, "X")
            self._jugador_2 = JugadorHumano(nombre_2, "O")

        elif modo == "2":
            # Humano vs Bot (aleatorio)
            nombre_1 = Consola.pedir_nombre("Jugador")

            self._jugador_1 = JugadorHumano(nombre_1, "X")
            self._jugador_2 = JugadorBot("Bot Aleatorio", "O")

        elif modo == "3":
            # Humano vs Bot Estratégico
            nombre_1 = Consola.pedir_nombre("Jugador")

            self._jugador_1 = JugadorHumano(nombre_1, "X")
            self._jugador_2 = JugadorStrategico("Bot Estratégico", "O", "X")

    # ---------------------------------------------------------
    #  El loop principal de una partida.
    #  Repite turno a turno hasta que alguien gane o haya empate.
    # ---------------------------------------------------------
    def _game_loop(self):

        partida_terminada = False

        while not partida_terminada:

            # Mostramos el tablero al comienzo de cada turno
            self._tablero.mostrar()

            # El jugador actual hace su jugada
            # No importa si es humano, bot o estratégico — el método es el mismo
            self._jugador_actual.hacer_jugada(self._tablero)

            # Verificamos si la jugada que acaba de hacer ganó la partida
            if self._tablero.hay_ganador():
                self._tablero.mostrar()
                Consola.mostrar_ganador(self._jugador_actual.get_nombre())
                partida_terminada = True

            # Verificamos si el tablero quedó lleno sin ganador
            elif self._tablero.hay_empate():
                self._tablero.mostrar()
                Consola.mostrar_empate()
                partida_terminada = True

            # Si la partida sigue, cambiamos el turno al otro jugador
            else:
                self._cambiar_turno()

    # ---------------------------------------------------------
    #  Alterna el turno entre jugador 1 y jugador 2.
    # ---------------------------------------------------------
    def _cambiar_turno(self):
        if self._jugador_actual == self._jugador_1:
            self._jugador_actual = self._jugador_2
        else:
            self._jugador_actual = self._jugador_1
