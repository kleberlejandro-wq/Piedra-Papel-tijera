"""Juego de Piedra, Papel o Tijera para consola."""
import random

OPCIONES = ('piedra', 'papel', 'tijera')
VICTORIAS = {('piedra', 'tijera'), ('papel', 'piedra'), ('tijera', 'papel')}


def determinar_ganador(usuario, pc):
    """Función pura: devuelve el resultado sin modificar datos externos."""
    if usuario not in OPCIONES or pc not in OPCIONES:
        raise ValueError('Opción inválida')
    if usuario == pc:
        return 'empate'
    return 'jugador' if (usuario, pc) in VICTORIAS else 'computadora'


def actualizar_marcador(marcador, resultado):
    """Devuelve un marcador nuevo, sin modificar el original."""
    return {clave: valor + int(clave == resultado)
            for clave, valor in marcador.items()}


def jugar():
    marcador = dict(jugador=0, computadora=0, empate=0)
    print('=== PIEDRA, PAPEL O TIJERA ===')
    while True:
        usuario = input('Elige piedra, papel, tijera o salir: ').strip().lower()
        if usuario == 'salir':
            break
        if usuario not in OPCIONES:
            print('Opción incorrecta. Intenta nuevamente.')
            continue
        pc = random.choice(OPCIONES)
        resultado = determinar_ganador(usuario, pc)
        marcador = actualizar_marcador(marcador, resultado)
        print('La computadora eligió:', pc)
        print({'jugador': '¡Ganaste!', 'computadora': '¡La computadora ganó!',
               'empate': '¡Empate!'}[resultado])
        print('Marcador:', marcador)
    print('Puntuación final:', marcador)
    print('Gracias por jugar.')


if __name__ == '__main__':
    jugar()
