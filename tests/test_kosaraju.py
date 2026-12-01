import unittest

from utilidades import grafo_de
from carga_datos import cargar_grafo
from kosaraju import es_fuertemente_conexo, kosaraju


class PruebasKosaraju(unittest.TestCase):
    def test_sencillo(self):
        """Ciclo A->B->C->A mas D sin regreso: componentes {A,B,C} y {D}."""
        g = grafo_de([("A", "B", 1), ("B", "C", 1), ("C", "A", 1), ("C", "D", 1)], dirigido=True)
        self.assertEqual(kosaraju(g), [["A", "B", "C"], ["D"]])

    def test_proyecto(self):
        """Ciudad original: todo es una sola componente. Al cerrar Z6->C7, Z6 queda aislada."""
        g = cargar_grafo()
        self.assertTrue(es_fuertemente_conexo(g))
        g.quitar_calle("Z6", "C7", ambos_sentidos=False)
        comps = kosaraju(g)
        self.assertEqual(len(comps), 2)
        self.assertIn(["Z6"], comps)

    def test_limite_un_vertice(self):
        """Un solo vertice es una componente por si mismo."""
        g = grafo_de([], vertices=["A"])
        self.assertEqual(kosaraju(g), [["A"]])

    def test_sin_solucion(self):
        """Cadena A->B->C: no existe ningun par con ida y vuelta, cada vertice esta solo."""
        g = grafo_de([("A", "B", 1), ("B", "C", 1)], dirigido=True)
        self.assertEqual(kosaraju(g), [["A"], ["B"], ["C"]])
        self.assertFalse(es_fuertemente_conexo(g))


if __name__ == "__main__":
    unittest.main()
