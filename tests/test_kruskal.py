import unittest

from utilidades import grafo_de
from carga_datos import cargar_grafo
from kruskal import es_arbol, kruskal


class PruebasKruskal(unittest.TestCase):
    def test_sencillo(self):
        """Triangulo A-B 1, B-C 2, A-C 3: se descarta A-C, costo 3."""
        aristas = [(1, "A", "B"), (2, "B", "C"), (3, "A", "C")]
        arbol, costo, conectado = kruskal("ABC", aristas)
        self.assertEqual(arbol, [(1, "A", "B"), (2, "B", "C")])
        self.assertEqual(costo, 3)
        self.assertTrue(conectado)

    def test_proyecto(self):
        """Red de fibra de la ciudad: 19 conexiones, costo 199, y es arbol."""
        g = cargar_grafo()
        arbol, costo, conectado = kruskal(g.vertices, g.aristas_no_dirigidas())
        self.assertEqual(len(arbol), 19)
        self.assertEqual(costo, 199)
        self.assertTrue(conectado)
        self.assertTrue(es_arbol(g.vertices, arbol)[0])
        self.assertFalse(es_arbol(g.vertices, g.aristas_no_dirigidas())[0])  # tiene redundancia

    def test_limite_empates_y_un_vertice(self):
        """Con todos los costos iguales se elige cualquier arbol de costo n-1; un vertice no necesita aristas."""
        aristas = [(1, "A", "B"), (1, "B", "C"), (1, "C", "A")]
        arbol, costo, conectado = kruskal("ABC", aristas)
        self.assertEqual((len(arbol), costo, conectado), (2, 2, True))
        self.assertEqual(kruskal(["A"], []), ([], 0, True))

    def test_sin_solucion(self):
        """Dos sectores sin calle entre ellos: no existe arbol de expansion (solo bosque)."""
        aristas = [(1, "A", "B"), (1, "C", "D")]
        arbol, costo, conectado = kruskal("ABCD", aristas)
        self.assertFalse(conectado)
        self.assertEqual(len(arbol), 2)
        ok, motivo = es_arbol("ABCD", aristas)
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
