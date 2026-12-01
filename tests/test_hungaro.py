import unittest

import utilidades  # noqa: F401  (agrega /src al path)
from carga_datos import cargar_brigadas, cargar_grafo, cargar_incidentes
from hungaro import PROHIBIDO, hungaro
from sistema import asignar_brigadas


class PruebasHungaro(unittest.TestCase):
    def test_sencillo(self):
        """Matriz 3x3 resoluble a mano: optimo 0->1, 1->0, 2->2 con costo 1+2+2 = 5."""
        costos = [[4, 1, 3],
                  [2, 0, 5],
                  [3, 2, 2]]
        asignacion, total = hungaro(costos)
        self.assertEqual(asignacion, [1, 0, 2])
        self.assertEqual(total, 5)

    def test_proyecto(self):
        """6 incidentes, 7 brigadas: todos cubiertos con 64 minutos en total."""
        asign, total = asignar_brigadas(cargar_grafo(), cargar_brigadas(), cargar_incidentes())
        self.assertEqual(total, 64)
        pares = {a["incidente"]["id"]: a["brigada"]["id"] for a in asign}
        self.assertEqual(pares["I3"], "B6")            # unica unidad para quimicos
        self.assertEqual(len(set(pares.values())), 6)  # ninguna brigada repetida

    def test_limite_mas_incidentes_que_brigadas(self):
        """3 incidentes y 2 brigadas: un incidente queda sin cubrir (el mas caro de cubrir)."""
        costos = [[1, 9],
                  [9, 1],
                  [5, 5]]
        asignacion, total = hungaro(costos)
        self.assertEqual(asignacion, [0, 1, None])
        self.assertEqual(total, 2)
        self.assertEqual(hungaro([]), ([], 0))

    def test_sin_solucion(self):
        """Dos fugas quimicas y una sola unidad de materiales peligrosos: no hay asignacion completa."""
        incidentes = [
            {"id": "I1", "descripcion": "", "zona": "Z3", "tipo": "quimico"},
            {"id": "I2", "descripcion": "", "zona": "Z1", "tipo": "quimico"},
        ]
        asign, _ = asignar_brigadas(cargar_grafo(), cargar_brigadas(), incidentes)
        sin_brigada = [a for a in asign if a["brigada"] is None]
        self.assertEqual(len(sin_brigada), 1)
        # Con costos todos prohibidos tampoco se asigna nada
        self.assertEqual(hungaro([[PROHIBIDO]]), ([None], 0))


if __name__ == "__main__":
    unittest.main()
