"""
grafo.py - Representacion de la ciudad como grafo.

ESTRUCTURA ELEGIDA: LISTA DE ADYACENCIA
    self.ady = { "E1": [Arista(destino="C1", tiempo=3, costo=12), ...], ... }

Por que lista de adyacencia y no matriz:
  * Una ciudad es un grafo DISPERSO: cada cruce se conecta con pocas calles
    (aqui 20 vertices y 30 calles, mientras una matriz tendria 20x20 = 400 celdas).
  * Memoria O(V + E) en lugar de O(V^2).
  * BFS, DFS, Dijkstra y Kosaraju recorren "los vecinos de u"; con la lista eso
    cuesta O(grado(u)), con la matriz costaria O(V) siempre.
  * Limitacion: preguntar "existe la calle u->v?" cuesta O(grado(u)) en vez de O(1).

El grafo es DIRIGIDO y PONDERADO:
  * Una calle de doble sentido se guarda como dos arcos (u->v y v->u).
  * Una calle de un solo sentido se guarda como un solo arco (u->v).
  * Cada arco tiene dos pesos:
      - tiempo : minutos de traslado (lo usa Dijkstra)
      - costo  : costo de instalar fibra optica en esa calle (lo usa Kruskal)
"""

from collections import namedtuple

# Un arco que sale de un vertice. Es inmutable y ligero.
Arista = namedtuple("Arista", ["destino", "tiempo", "costo"])


class Grafo:
    def __init__(self):
        self.vertices = {}  # id -> {"nombre": ..., "tipo": ..., "sector": ...}
        self.ady = {}       # id -> lista de Arista (arcos que SALEN del vertice)

    # ------------------------------------------------------------------ #
    # Construccion
    # ------------------------------------------------------------------ #
    def agregar_vertice(self, vid, nombre="", tipo="cruce", sector=""):
        """Agrega una ubicacion de la ciudad (si ya existe, solo actualiza datos)."""
        self.vertices[vid] = {"nombre": nombre or vid, "tipo": tipo, "sector": sector}
        self.ady.setdefault(vid, [])

    def agregar_calle(self, u, v, tiempo, costo=0, doble_sentido=True):
        """Agrega la calle u-v. Si es de doble sentido se guardan ambos arcos."""
        for x in (u, v):
            if x not in self.vertices:
                self.agregar_vertice(x)
        self.ady[u].append(Arista(v, tiempo, costo))
        if doble_sentido:
            self.ady[v].append(Arista(u, tiempo, costo))

    def quitar_calle(self, u, v, ambos_sentidos=True):
        """Cierra la calle u->v (y v->u si ambos_sentidos). Devuelve cuantos arcos quito.
        Sirve para simular accidentes, obras o calles bloqueadas."""
        quitados = 0
        antes = len(self.ady.get(u, []))
        self.ady[u] = [a for a in self.ady.get(u, []) if a.destino != v]
        quitados += antes - len(self.ady[u])
        if ambos_sentidos:
            antes = len(self.ady.get(v, []))
            self.ady[v] = [a for a in self.ady.get(v, []) if a.destino != u]
            quitados += antes - len(self.ady[v])
        return quitados

    # ------------------------------------------------------------------ #
    # Consultas
    # ------------------------------------------------------------------ #
    def vecinos(self, u):
        """Arcos que salen de u."""
        return self.ady.get(u, [])

    def num_vertices(self):
        return len(self.vertices)

    def num_arcos(self):
        return sum(len(lista) for lista in self.ady.values())

    def vertices_de_tipo(self, tipo):
        """Ej. vertices_de_tipo('hospital') -> ['H1', 'H2', 'H3']"""
        return [v for v, info in self.vertices.items() if info["tipo"] == tipo]

    def nombre(self, vid):
        return self.vertices.get(vid, {}).get("nombre", vid)

    def transpuesto(self):
        """Grafo con TODOS los arcos invertidos (u->v pasa a ser v->u).
        Lo necesita Kosaraju en su segunda pasada."""
        t = Grafo()
        for vid, info in self.vertices.items():
            t.agregar_vertice(vid, info["nombre"], info["tipo"], info["sector"])
        for u, arcos in self.ady.items():
            for a in arcos:
                t.ady[a.destino].append(Arista(u, a.tiempo, a.costo))
        return t

    def aristas_no_dirigidas(self):
        """Lista de calles SIN direccion: (costo, u, v), una sola vez por par {u, v}.
        Para la red de fibra optica el sentido de circulacion no importa.
        Si hay dos arcos para el mismo par se conserva el de menor costo."""
        mejor = {}
        for u, arcos in self.ady.items():
            for a in arcos:
                clave = tuple(sorted((u, a.destino)))
                if clave not in mejor or a.costo < mejor[clave]:
                    mejor[clave] = a.costo
        return [(costo, u, v) for (u, v), costo in mejor.items()]

    def no_dirigido(self):
        """Diccionario de adyacencia SIN direccion {u: set(vecinos)}.
        Lo usan el chequeo de bipartito y la verificacion de arbol."""
        g = {v: set() for v in self.vertices}
        for u, arcos in self.ady.items():
            for a in arcos:
                g[u].add(a.destino)
                g[a.destino].add(u)
        return g
