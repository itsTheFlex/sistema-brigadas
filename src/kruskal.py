"""
ALGORITMO 4 - Kruskal (Arbol de Expansion Minima) + verificacion de arbol

Problema que resuelve en la ciudad:
    "Queremos tender fibra optica para comunicar TODAS las ubicaciones
     (estaciones, hospitales, zonas) gastando lo MENOS posible."
    Basta con un arbol (n-1 conexiones, sin ciclos): cualquier conexion extra
    seria redundante y costaria dinero.

Idea:
    1) Ordenar todas las calles por costo de menor a mayor.
    2) Recorrerlas en ese orden; tomar una calle SOLO si une dos grupos que aun
       no estaban conectados (si ya estaban conectados, formaria un ciclo).
    3) Para saber rapido si dos vertices ya estan en el mismo grupo se usa la
       estructura UNION-FIND (conjuntos disjuntos).
    Se detiene al juntar n-1 aristas. Si al final hay menos, la ciudad no esta
    conectada y no existe arbol de expansion (se obtiene un "bosque").

Por que Kruskal y no Prim: el grafo es disperso (E ~ 1.5 V) y Kruskal trabaja
    directamente con la lista de aristas; ademas Union-Find sirve tambien para
    verificar si un grafo es arbol (tema E del proyecto).

Complejidad: O(E log E) tiempo (dominado por el ordenamiento), O(V + E) memoria.
"""


class UnionFind:
    """Conjuntos disjuntos con compresion de caminos y union por rango.
    Ambas operaciones cuestan practicamente O(1) (O(alfa(n)) amortizado)."""

    def __init__(self, elementos):
        self.padre = {x: x for x in elementos}
        self.rango = {x: 0 for x in elementos}

    def encontrar(self, x):
        """Representante del grupo de x. Comprime el camino al subir."""
        if self.padre[x] != x:
            self.padre[x] = self.encontrar(self.padre[x])
        return self.padre[x]

    def unir(self, a, b):
        """Une los grupos de a y b. Devuelve False si ya estaban juntos (ciclo)."""
        ra, rb = self.encontrar(a), self.encontrar(b)
        if ra == rb:
            return False
        if self.rango[ra] < self.rango[rb]:   # el arbol mas bajo cuelga del mas alto
            ra, rb = rb, ra
        self.padre[rb] = ra
        if self.rango[ra] == self.rango[rb]:
            self.rango[ra] += 1
        return True


def kruskal(vertices, aristas):
    """
    vertices : iterable de ids
    aristas  : lista de tuplas (costo, u, v) SIN direccion

    Devuelve (arbol, costo_total, conectado):
        arbol       : lista de (costo, u, v) elegidas
        costo_total : suma de costos del arbol
        conectado   : True si el arbol toca TODOS los vertices (n-1 aristas)
    """
    vertices = list(vertices)
    uf = UnionFind(vertices)
    arbol = []
    costo_total = 0

    for costo, u, v in sorted(aristas):       # de la mas barata a la mas cara
        if uf.unir(u, v):                      # solo si NO forma ciclo
            arbol.append((costo, u, v))
            costo_total += costo
            if len(arbol) == len(vertices) - 1:
                break                          # ya estan todos conectados

    conectado = len(vertices) <= 1 or len(arbol) == len(vertices) - 1
    return arbol, costo_total, conectado


def es_arbol(vertices, aristas):
    """
    Verifica si el grafo NO dirigido (vertices, aristas) es un arbol:
        1) tiene exactamente n-1 aristas,
        2) no tiene ciclos,
        3) es conexo.
    Devuelve (True/False, motivo).
    """
    vertices = list(vertices)
    n = len(vertices)
    if n == 0:
        return False, "El grafo no tiene vertices"
    if len(aristas) != n - 1:
        return False, f"Tiene {len(aristas)} aristas y un arbol de {n} vertices necesita {n - 1}"
    uf = UnionFind(vertices)
    for _, u, v in aristas:
        if not uf.unir(u, v):
            return False, f"Hay un ciclo (la arista {u}-{v} es redundante)"
    # n-1 aristas sin ciclos implica conexo, pero lo comprobamos explicitamente
    raices = {uf.encontrar(v) for v in vertices}
    if len(raices) != 1:
        return False, f"No es conexo: hay {len(raices)} grupos separados"
    return True, "Es conexo, no tiene ciclos y tiene n-1 aristas"
