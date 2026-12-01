"""
ALGORITMO 5 - Verificacion de grafo bipartito (coloreo con 2 colores por BFS)

Problema que resuelve en la ciudad:
    Antes de asignar brigadas a incidentes se construye el grafo de
    COMPATIBILIDAD: una arista brigada-incidente si la brigada puede atender
    ese tipo de incidente. Para aplicar pareos/asignacion el grafo debe ser
    BIPARTITO: sus vertices se dividen en dos lados (brigadas | incidentes) y
    toda arista va de un lado al otro. Este algoritmo lo comprueba.
    Tambien sirve para mostrar que la red de calles NO es bipartita (tiene
    ciclos impares, por ejemplo el triangulo E1-C1-H1).

Idea:
    Pintar con BFS: el primer vertice de cada componente es color 0, sus
    vecinos color 1, los vecinos de esos color 0, ... Si alguna vez una arista
    une dos vertices del MISMO color, hay un ciclo impar y NO es bipartito.

Complejidad: O(V + E) tiempo, O(V) memoria.
"""

from collections import deque


def es_bipartito(ady):
    """
    ady : diccionario NO dirigido {vertice: iterable de vecinos}

    Devuelve (True, colores) si es bipartito, donde colores = {vertice: 0 o 1};
    o (False, (u, v)) con la arista que conecta dos vertices del mismo color.
    """
    color = {}
    for inicio in ady:                      # se repite por cada componente
        if inicio in color:
            continue
        color[inicio] = 0
        cola = deque([inicio])
        while cola:
            u = cola.popleft()
            for v in ady[u]:
                if v not in color:
                    color[v] = 1 - color[u]   # el vecino lleva el color contrario
                    cola.append(v)
                elif color[v] == color[u]:    # conflicto: ciclo de longitud impar
                    return False, (u, v)
    return True, color


def particion(colores):
    """Separa el resultado de es_bipartito en los dos lados: (lado0, lado1)."""
    lado0 = sorted(v for v, c in colores.items() if c == 0)
    lado1 = sorted(v for v, c in colores.items() if c == 1)
    return lado0, lado1
