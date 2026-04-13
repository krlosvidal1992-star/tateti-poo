from abc import ABC, abstractmethod
import random
import math

class Jugador(ABC):# creamos el molde para los jugadores
    def __init__(self, nombre, simbolo):
        self.nombre = nombre
        self.simbolo = simbolo

    @abstractmethod # generamos  un contrato para las clases hijas
    def elegir_movimiento(self, tablero):
        """Contrato: Cada clase hija define su inteligencia."""
        pass

# HIJA 1: HUMANO
class Humano(Jugador): # movimientos por input del usuario
    def elegir_movimiento(self, tablero):
        libres = tablero.obtener_celdas_libres()
        while True: # filtro para no romper el codigo 
            try:
                mov = int(input(f"🕹️ {self.nombre} ({self.simbolo}), elige (0-8): "))
                if mov in libres: return mov
                print("⚠️ Posición ocupada o inválida.")
            except ValueError:
                print("❌ Ingresa un número del 0 al 8.")

# HIJA 2: IA FÁCIL (Aleatoria)
class RobotFacil(Jugador): # movimientos aleatorios
    def elegir_movimiento(self, tablero):
        print(f"🤖 {self.nombre} está eligiendo al azar...")
        return random.choice(tablero.obtener_celdas_libres())

# HIJA 3: IA MAESTRA (Minimax) movimientos inteligente 
class IAMaestra(Jugador):
    def elegir_movimiento(self, tablero):
        print(f"🧠 {self.nombre} calculando mejor jugada...")
        mejor_p = -math.inf
        mejor_m = None
        for m in tablero.obtener_celdas_libres():
            tablero.marcar(m, self.simbolo)
            p = self.__minimax(tablero, 0, False)
            tablero.desmarcar(m)
            if p > mejor_p:
                mejor_p, mejor_m = p, m
        return mejor_m

    def __minimax(self, tablero, prof, es_max):# puntaje de victoria, derrota o empate
        rival = "X" if self.simbolo == "O" else "O"
        if tablero.verificar_ganador(self.simbolo): return 10 - prof
        if tablero.verificar_ganador(rival): return prof - 10
        if not tablero.obtener_celdas_libres(): return 0

        if es_max: # realiza el movimiento inteligente 
            mejor = -math.inf
            for m in tablero.obtener_celdas_libres():
                tablero.marcar(m, self.simbolo)
                mejor = max(mejor, self.__minimax(tablero, prof + 1, False))
                tablero.desmarcar(m)
            return mejor
        else:# simula el movimiento del rival
            peor = math.inf
            for m in tablero.obtener_celdas_libres():
                tablero.marcar(m, rival)
                peor = min(peor, self.__minimax(tablero, prof + 1, True))
                tablero.desmarcar(m)
            return peor