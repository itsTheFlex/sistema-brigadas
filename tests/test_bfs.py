import unittest

from utilidades import grafo_de
from bfs import bfs, camino_bfs, no_alcanzables
from carga_datos import cargar_grafo


class PruebasBFS(unittest.TestCase):
    def test_sencillo(self):
        """A-B, A-C, B-D: niveles comprobables a mano."""
        g = grafo_de([("A", "B", 1), ("A", "C", 1), ("B", "D", 1)])
        orden, nivel, padre = bfs(g, "A")
        self.assertEqual(orden, ["A", "B", "C", "D"])
        self.assertEqual(nivel, {"A": 0, "B": 1, "C": 1, "D": 2})
        self.assertEqual(camino_bfs(padre, "D"), ["A", "B", "D"])

    def test_proyecto(self):
        """Cada estacion alcanza las 20 ubicaciones de la ciudad."""
        g = cargar_grafo()
        for estacion in ("E1", "E2", "E3"):
            _, nivel, _ = bfs(g, estacion)
            self.assertEqual(len(nivel), 20)
        _, nivel, _ = bfs(g, "E1")
        self.assertEqual(nivel["Z1"], 2)   # E1 -> C1 -> Z1

    def test_limite_vertice_aislado(self):
        """Un vertice sin calles solo se alcanza a si mismo."""
        g = grafo_de([("A", "B", 1)], vertices=["X"])
        orden, nivel, _ = bfs(g, "X")
        self.assertEqual(orden, ["X"])
        self.assertEqual(nivel, {"X": 0})

    def test_sin_solucion(self):
        """Calle de un solo sentido A->B: desde B no se puede llegar a A."""
        g = grafo_de([("A", "B", 1)], dirigido=True)
        self.assertEqual(no_alcanzables(g, "B"), ["A"])
        _, _, padre = bfs(g, "B")
        self.assertIsNone(camino_bfs(padre, "A"))
        with self.assertRaises(ValueError):
            bfs(g, "NO_EXISTE")


if __name__ == "__main__":
    unittest.main()
