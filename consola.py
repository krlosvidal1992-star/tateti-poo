# ============================================================
#  consola.py
#  Contiene la clase Consola — la interfaz con el usuario.
#  Su única responsabilidad es:
#    - Mostrar mensajes en pantalla
#    - Leer inputs del usuario
#
#  NO tiene lógica del juego — eso lo hace motor.py
#  NO conoce las reglas — eso lo hace dominio.py
#  Es una capa de comunicación pura.
# ============================================================


# ============================================================
#  CLASE: Consola
#  Todos sus métodos son estáticos — no necesita ser instanciada.
#  Se usa directamente: Consola.mostrar_bienvenida()
# ============================================================

class Consola:

    @staticmethod
    def mostrar_bienvenida():
        print()
        print("  ╔══════════════════════════════╗")
        print("  ║        TATETI en Python       ║")
        print("  ║   Programación Orientada      ║")
        print("  ║        a Objetos              ║")
        print("  ╚══════════════════════════════╝")
        print()

    @staticmethod
    def elegir_modo():
        """
        Le muestra al usuario los modos disponibles y devuelve
        la opción que eligió (como string: '1', '2' o '3').
        """
        print("  ¿Cómo querés jugar?")
        print()
        print("    1. Humano vs Humano")
        print("    2. Humano vs Bot Aleatorio")
        print("    3. Humano vs Bot Estratégico")
        print()

        opcion_valida = False

        while not opcion_valida:
            opcion = input("  Elegí una opción (1, 2 o 3): ").strip()

            if opcion in ["1", "2", "3"]:
                opcion_valida = True
            else:
                print("  Por favor escribí 1, 2 o 3.")

        print()
        return opcion

    @staticmethod
    def pedir_nombre(rol):
        """
        Le pide al usuario que ingrese un nombre para el jugador indicado.
        'rol' puede ser 'Jugador 1', 'Jugador 2', etc.
        """
        nombre = input(f"  Nombre del {rol}: ").strip()

        # Si no escribió nada le ponemos un nombre por defecto
        if nombre == "":
            nombre = rol

        return nombre

    @staticmethod
    def mostrar_ganador(nombre):
        print()
        print("  ══════════════════════════════")
        print(f"  🏆  ¡{nombre} ganó la partida!")
        print("  ══════════════════════════════")
        print()

    @staticmethod
    def mostrar_empate():
        print()
        print("  ══════════════════════════════")
        print("  🤝  ¡Empate! Nadie ganó.")
        print("  ══════════════════════════════")
        print()

    @staticmethod
    def preguntar_revancha():
        """
        Le pregunta al usuario si quiere jugar otra partida.
        Devuelve True si quiere seguir, False si quiere salir.
        """
        respuesta = input("  ¿Querés jugar de nuevo? (s/n): ").strip().lower()

        # Cualquier cosa que empiece con 's' se toma como sí
        return respuesta == "s"

    @staticmethod
    def mostrar_despedida():
        print()
        print("  ¡Gracias por jugar! Hasta la próxima.")
        print()
