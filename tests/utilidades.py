"""Funciones de apoyo para las pruebas: agregan /src al path y construyen grafos chicos."""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "src"))

from grafo import Grafo  # noqa: E402


def grafo_de(calles, vertices=(), dirigido=False):
    """calles: lista de (u, v, tiempo) o (u, v, tiempo, costo)."""
    g = Grafo()
    for v in vertices:
        g.agregar_vertice(v)
    for c in calles:
        u, v, t = c[0], c[1], c[2]
        costo = c[3] if len(c) > 3 else t
        g.agregar_calle(u, v, t, costo, doble_sentido=not dirigido)
    return g
