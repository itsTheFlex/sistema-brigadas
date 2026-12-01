"""
ALGORITMO 1 - BFS (Busqueda en Anchura)

Problema que resuelve en la ciudad:
    "Desde la estacion E1, a que ubicaciones puede llegar una unidad de emergencia
     y a cuantas calles (saltos) de distancia esta cada una?"
    Las ubicaciones que NO aparecen en el resultado son sectores inalcanzables.

Idea:
    Se explora el grafo por "capas": primero el origen, luego todos sus vecinos
    (nivel 1), luego los vecinos de esos (nivel 2), etc. Para lograr ese orden se
    usa una COLA (FIFO): el primero que entra es el primero que se procesa.

Por que BFS y no DFS aqui: BFS da ademas el numero MINIMO de calles para llegar
    a cada vertice (sin considerar pesos), lo que es util para saber que tan
    "lejos" en conectividad esta cada zona.

Complejidad: O(V + E) tiempo, O(V) memoria.
"""

from collections import deque


def bfs(grafo, origen):
    """
    Recorre el grafo dirigido desde 'origen'.

    Devuelve tres cosas:
        orden : lista de vertices en el orden en que fueron visitados
        nivel : {vertice: numero minimo de calles desde el origen}
        padre : {vertice: vertice desde el que se descubrio} (para reconstruir rutas)
    """
    if origen not in grafo.vertices:
        raise ValueError(f"El vertice {origen} no existe en el grafo")

    nivel = {origen: 0}       # tambien funciona como conjunto de "visitados"
    padre = {origen: None}
    orden = []
    cola = deque([origen])

    while cola:
        u = cola.popleft()                    # sacamos el mas antiguo (FIFO)
        orden.append(u)
        for arista in grafo.vecinos(u):
            v = arista.destino
            if v not in nivel:                # si nunca lo habiamos visto...
                nivel[v] = nivel[u] + 1       # ...esta una capa mas lejos que u
                padre[v] = u
                cola.append(v)
    return orden, nivel, padre


def no_alcanzables(grafo, origen):
    """Vertices a los que NO se puede llegar desde 'origen' (sectores aislados)."""
    _, nivel, _ = bfs(grafo, origen)
    return sorted(v for v in grafo.vertices if v not in nivel)


def camino_bfs(padre, destino):
    """Reconstruye la ruta con menos calles hasta 'destino' usando el diccionario padre."""
    if destino not in padre:
        return None
    camino = []
    while destino is not None:
        camino.append(destino)
        destino = padre[destino]
    return camino[::-1]
