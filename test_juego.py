import unittest
from unittest.mock import patch
from io import StringIO
from main import determinar_ganador, actualizar_marcador, jugar


class TestJuego(unittest.TestCase):
    def test_nueve_combinaciones(self):
        casos = [('piedra','piedra','empate'), ('piedra','papel','computadora'),
                 ('piedra','tijera','jugador'), ('papel','piedra','jugador'),
                 ('papel','papel','empate'), ('papel','tijera','computadora'),
                 ('tijera','piedra','computadora'), ('tijera','papel','jugador'),
                 ('tijera','tijera','empate')]
        for a,b,r in casos:
            with self.subTest(a=a,b=b):
                self.assertEqual(determinar_ganador(a,b),r)

    def test_invalida(self):
        with self.assertRaises(ValueError):
            determinar_ganador('agua','papel')

    def test_marcador_inmutable(self):
        original = dict(jugador=0, computadora=0, empate=0)
        for clave in original:
            with self.subTest(clave=clave):
                nuevo = actualizar_marcador(original, clave)
                self.assertEqual(nuevo[clave],1)
                self.assertEqual(sum(nuevo.values()),1)
                self.assertEqual(sum(original.values()),0)

    @patch('main.random.choice', return_value='tijera')
    @patch('builtins.input', side_effect=['agua',' PIEDRA ','salir'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_consola(self, salida, entrada, azar):
        jugar()
        self.assertIn('Opción incorrecta', salida.getvalue())
        self.assertIn('¡Ganaste!', salida.getvalue())
        self.assertIn('Puntuación final:', salida.getvalue())
        azar.assert_called_once()

if __name__ == '__main__':
    unittest.main()
