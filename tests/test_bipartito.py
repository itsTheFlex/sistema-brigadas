import unittest

import utilidades  # noqa: F401  (agrega /src al path)
from bipartito import es_bipartito, particion
from carga_datos import cargar_brigadas, cargar_grafo, cargar_incidentes
from sistema import grafo_compatibilidad


class PruebasBipartito(unittest.TestCase):
    def test_sencillo(self):
        """Cuadrado A-B-C-D-A (ciclo par): A,C de un color y B,D del otro."""
        ady = {"A": ["B", "D"], "B": ["A", "C"], "C": ["B", "D"], "D": ["C", "A"]}
        ok, colores = es_bipartito(ady)
        self.assertTrue(ok)
        self.assertEqual(particion(colores), (["A", "C"], ["B", "D"]))

    def test_proyecto(self):
        """El grafo brigadas-incidentes es bipartito: brigadas de un lado, incidentes del otro."""
        ady = grafo_compatibilidad(cargar_brigadas(), cargar_incidentes())
        ok, colores = es_bipartito(ady)
        self.assertTrue(ok)
        lado0, lado1 = particion(colores)
        self.assertTrue(all(x.startswith("B") for x in lado0))
        self.assertTrue(all(x.startswith("I") for x in lado1))

    def test_limite_vertices_sueltos_y_vacio(self):
        """Grafo vacio y vertices sin aristas son bipartitos."""
        self.assertEqual(es_bipartito({}), (True, {}))
        ok, _ = es_bipartito({"A": [], "B": []})
        self.assertTrue(ok)

    def test_sin_solucion(self):
        """Triangulo (ciclo impar) y la red de calles real NO son bipartitos."""
        ok, conflicto = es_bipartito({"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]})
        self.assertFalse(ok)
        self.assertEqual(len(conflicto), 2)
        self.assertFalse(es_bipartito(cargar_grafo().no_dirigido())[0])


if __name__ == "__main__":
    unittest.main()
