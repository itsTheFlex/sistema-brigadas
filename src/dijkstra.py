"""
ALGORITMO 3 - Dijkstra (Camino mas corto)

Problema que resuelve en la ciudad:
    "Cual es la ruta MAS RAPIDA desde la base de una ambulancia hasta el incidente,
     y del incidente al hospital mas cercano? Cuantos minutos tarda?"

Por que Dijkstra:
    Los pesos son tiempos de traslado en minutos, que SIEMPRE son >= 0.
    Con pesos no negativos Dijkstra es correcto y mas rapido que Bellman-Ford
    (O(V*E)) o Floyd-Warshall (O(V^3)). Si hubiera pesos negativos NO serviria.

Idea:
    Se mantiene la distancia tentativa a cada vertice. Con una COLA DE PRIORIDAD
    (heap) se saca siempre el vertice no definitivo con menor distancia; esa
    distancia ya es la minima (no puede mejorar porque no hay pesos negativos).
    Luego se "relaja" cada calle que sale de el:
        si dist[u] + peso(u,v) < dist[v]  ->  dist[v] mejora y su padre es u.

Complejidad: O((V + E) log V) tiempo con heap binario, O(V) memoria.
"""

import heapq

INFINITO = float("inf")


def dijkstra(grafo, origen, peso="tiempo"):
    """
    Distancias minimas desde 'origen' a todos los vertices.
    'peso' puede ser "tiempo" (minutos) o "costo".

    Devuelve:
        dist   : {vertice: distancia minima}  (INFINITO si no se puede llegar)
        previo : {vertice: vertice anterior en la ruta minima}
    """
    if origen not in grafo.vertices:
        raise ValueError(f"El vertice {origen} no existe en el grafo")

    dist = {v: INFINITO for v in grafo.vertices}
    previo = {v: None for v in grafo.vertices}
    dist[origen] = 0
    heap = [(0, origen)]                 # (distancia, vertice)
    definitivo = set()

    while heap:
        d, u = heapq.heappop(heap)       # vertice pendiente mas cercano
        if u in definitivo:              # entrada vieja del heap: se ignora
            continue
        definitivo.add(u)
        for arista in grafo.vecinos(u):
            w = getattr(arista, peso)
            if w < 0:
                raise ValueError("Dijkstra no admite pesos negativos")
            nueva = d + w
            if nueva < dist[arista.destino]:          # RELAJACION
                dist[arista.destino] = nueva
                previo[arista.destino] = u
                heapq.heappush(heap, (nueva, arista.destino))
    return dist, previo


def reconstruir_camino(previo, origen, destino):
    """Lista de vertices de origen a destino, o None si no hay ruta."""
    camino = []
    actual = destino
    while actual is not None:
        camino.append(actual)
        if actual == origen:
            return camino[::-1]
        actual = previo[actual]
    return None  # se llego al inicio de la cadena sin pasar por el origen


def ruta_mas_corta(grafo, origen, destino, peso="tiempo"):
    """Atajo: (distancia, camino) de origen a destino. (INFINITO, None) si no hay ruta."""
    dist, previo = dijkstra(grafo, origen, peso)
    if dist[destino] == INFINITO:
        return INFINITO, None
    return dist[destino], reconstruir_camino(previo, origen, destino)


def mas_cercano(grafo, origen, candidatos, peso="tiempo"):
    """
    De una lista de destinos (ej. hospitales), regresa (destino, distancia, camino)
    del mas cercano a 'origen'. Un solo Dijkstra sirve para todos los candidatos.
    Devuelve (None, INFINITO, None) si ninguno es alcanzable.
    """
    dist, previo = dijkstra(grafo, origen, peso)
    mejor = min(candidatos, key=lambda c: dist[c], default=None)
    if mejor is None or dist[mejor] == INFINITO:
        return None, INFINITO, None
    return mejor, dist[mejor], reconstruir_camino(previo, origen, mejor)
