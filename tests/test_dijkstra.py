import unittest

from utilidades import grafo_de
from carga_datos import cargar_grafo
from dijkstra import INFINITO, dijkstra, mas_cercano, ruta_mas_corta


class PruebasDijkstra(unittest.TestCase):
    def test_sencillo(self):
        """A-B 1, B-C 2, A-C 5: el camino largo en calles (A-B-C = 3) gana al directo (5)."""
        g = grafo_de([("A", "B", 1), ("B", "C", 2), ("A", "C", 5)])
        self.assertEqual(ruta_mas_corta(g, "A", "C"), (3, ["A", "B", "C"]))

    def test_proyecto(self):
        """De la estacion E1 a Las Lomas (Z6) y hospital mas cercano a Z3."""
        g = cargar_grafo()
        self.assertEqual(ruta_mas_corta(g, "E1", "Z6"), (17, ["E1", "C1", "C4", "C8", "Z6"]))
        h, t, camino = mas_cercano(g, "Z3", ["H1", "H2", "H3"])
        self.assertEqual((h, t, camino), ("H3", 3, ["Z3", "H3"]))

    def test_limite_origen_igual_destino(self):
        """Ir de un punto a si mismo cuesta 0. Ademas se rechazan pesos negativos."""
        g = grafo_de([("A", "B", 4)])
        self.assertEqual(ruta_mas_corta(g, "A", "A"), (0, ["A"]))
        g2 = grafo_de([("A", "B", -1)], dirigido=True)
        with self.assertRaises(ValueError):
            dijkstra(g2, "A")

    def test_sin_solucion(self):
        """Sin calle hacia C la distancia es infinita y no hay ruta."""
        g = grafo_de([("A", "B", 1)], vertices=["C"])
        self.assertEqual(ruta_mas_corta(g, "A", "C"), (INFINITO, None))
        self.assertEqual(mas_cercano(g, "A", ["C"]), (None, INFINITO, None))


if __name__ == "__main__":
    unittest.main()
