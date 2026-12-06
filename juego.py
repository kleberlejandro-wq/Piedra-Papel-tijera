
import random

# Opciones disponibles del juego
opciones = ["piedra", "papel", "tijera"]

# Contadores del marcador
victorias = 0
derrotas = 0
empates = 0

print("================================")
print("     PIEDRA, PAPEL O TIJERA")
print("================================")

# Bucle principal del juego
while True:

    print("\n1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Salir")

    seleccion = input("Selecciona una opción: ")

    # Finalizar el juego
    if seleccion == "4":
        break

    # Validar la opción ingresada
    if seleccion not in ["1", "2", "3"]:
        print("Opción incorrecta. Intenta nuevamente.")
        continue

    jugador = opciones[int(seleccion) - 1]

    # Generar jugada de la computadora
    computadora = random.choice(opciones)

    print("\nTu elección:", jugador)
    print("Computadora:", computadora)

    # Determinar el resultado de la partida
    if jugador == computadora:
        print("¡Empate!")
        empates += 1

    elif (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        print("¡Ganaste!")
        victorias += 1

    else:
        print("¡La computadora gana!")
        derrotas += 1

    # Mostrar marcador actualizado
    print("\n----- MARCADOR -----")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)

# Mostrar resultados finales
print("\n===== RESULTADOS FINALES =====")
print("Victorias:", victorias)
print("Derrotas:", derrotas)
print("Empates:", empates)
print("Gracias por jugar.")
