from modelos import Humano, RobotFacil, IAMaestra
from motor import Juego

def ejecutar(): # Función principal para iniciar la simulación
    print("====================================")
    print("   SISTEMA DE SIMULACIÓN - TATETI   ")
    print("====================================")
    
    nombre = input("Ingresa tu nombre: ") # El nombre se maneja dentro de la clase Humano
    print("\nSelecciona Oponente:")
    print("1. Robot Fácil (Chatarrero)")
    print("2. IA Maestra (Deep-Penguin)")
    
    opcion = input("Elige (1 o 2): ")
    
    # POLIMORFISMO: Creamos el objeto según la elección
    usuario = Humano(nombre, "X")
    if opcion == "1":
        rival = RobotFacil("Chatarrero", "O")
    else:
        rival = IAMaestra("Deep-Penguin", "O")
    
    # Iniciamos el motor
    partida = Juego(usuario, rival) # El motor se encarga de la lógica del juego,
    partida.jugar() # y el tablero se muestra dentro del motor,

if __name__ == "__main__":# Punto de entrada del programa
    ejecutar() # Ejecutamos la función principal para iniciar la simulación