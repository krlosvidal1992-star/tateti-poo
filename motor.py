class Tablero:
    def __init__(self):
        # ENCAPSULAMIENTO: Atributo privado
        self.__cuadricula = [" " for _ in range(9)]

    def obtener_celdas_libres(self):
        return [i for i, val in enumerate(self.__cuadricula) if val == " "]

    def marcar(self, pos, sim):
        self.__cuadricula[pos] = sim

    def desmarcar(self, pos):
        self.__cuadricula[pos] = " "

    def mostrar(self):
        c = self.__cuadricula
        print(f"\n {c[0]} | {c[1]} | {c[2]} \n-----------")
        print(f" {c[3]} | {c[4]} | {c[5]} \n-----------")
        print(f" {c[6]} | {c[7]} | {c[8]} \n")

    def verificar_ganador(self, s):
        combos = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a, b, c in combos:
            # 2. Verificamos si las tres posiciones tienen el mismo símbolo 's'
            if self.__cuadricula[a] == s and self.__cuadricula[b] == s and self.__cuadricula[c] == s:
                # 3. Si encontramos una coincidencia, devolvemos True inmediatamente
                return True
        
        # 4. Si después de revisar todos los combos ninguno coincidió, devolvemos False
        return False

class Juego:# la lógica del juego 
    def __init__(self, j1, j2):
        self.tablero = Tablero()
        self.jugadores = [j1, j2]
        self.turno = 0

    def jugar(self):
        print("--- SIMULACIÓN  ACTIVA ---")
        while self.tablero.obtener_celdas_libres():# mientras haya celdas libres, el juego continúa
            self.tablero.mostrar()
            actual = self.jugadores[self.turno % 2]
            mov = actual.elegir_movimiento(self.tablero) 
            self.tablero.marcar(mov, actual.simbolo)

            if self.tablero.verificar_ganador(actual.simbolo):# verificamos si el jugador actual ha ganado después de su movimiento
                self.tablero.mostrar()#mostrar jugada ganadora
                print(f"🏆 ¡{actual.nombre} ha ganado!")
                return
            self.turno += 1
        self.tablero.mostrar() # mostrar el tablero final en caso de empate
        print("🤝 Empate. La colonia resiste.")
        