"""
ALGORITMO 2 - Kosaraju (Componentes Fuertemente Conexas, SCC)

Problema que resuelve en la ciudad:
    Hay calles de UN SOLO SENTIDO. Una componente fuertemente conexa es un grupo
    de ubicaciones donde desde cualquiera se puede ir a cualquier otra Y regresar.
    Si una zona queda sola en su propia componente, significa que una ambulancia
    puede entrar pero no salir (o salir pero no entrar): un problema de vialidad.

Idea (dos pasadas de DFS):
    1) DFS sobre el grafo original. Cada vertice se apila cuando TERMINA
       (orden de finalizacion). El ultimo en terminar pertenece a una componente
       "fuente".
    2) Se invierten todas las calles (grafo transpuesto) y se hace DFS en el
       orden inverso de finalizacion. Cada DFS de esta segunda pasada encuentra
       exactamente UNA componente fuertemente conexa, porque al invertir los
       arcos ya no se puede "escapar" hacia otra componente.

Complejidad: O(V + E) tiempo (dos DFS + construir el transpuesto), O(V + E) memoria.
"""

import sys

# La DFS es recursiva por claridad. Para grafos grandes se sube el limite.
sys.setrecursionlimit(10000)


def _dfs_orden(grafo, u, visitado, pila):
    """Primera pasada: DFS que agrega u a la pila cuando termina de explorarlo."""
    visitado.add(u)
    for arista in grafo.vecinos(u):
        if arista.destino not in visitado:
            _dfs_orden(grafo, arista.destino, visitado, pila)
    pila.append(u)  # u termina despues de todos sus descendientes


def _dfs_componente(grafo_t, u, visitado, componente):
    """Segunda pasada: DFS en el transpuesto que junta una componente."""
    visitado.add(u)
    componente.append(u)
    for arista in grafo_t.vecinos(u):
        if arista.destino not in visitado:
            _dfs_componente(grafo_t, arista.destino, visitado, componente)


def kosaraju(grafo):
    """
    Devuelve la lista de componentes fuertemente conexas.
    Cada componente es una lista ordenada de ids de vertices.
    Las componentes se devuelven de mayor a menor tamano.
    """
    # Paso 1: orden de finalizacion en el grafo original
    visitado = set()
    pila = []
    for v in grafo.vertices:
        if v not in visitado:
            _dfs_orden(grafo, v, visitado, pila)

    # Paso 2: invertir todas las calles
    grafo_t = grafo.transpuesto()

    # Paso 3: DFS en el transpuesto, tomando vertices del tope de la pila
    visitado = set()
    componentes = []
    while pila:
        v = pila.pop()
        if v not in visitado:
            componente = []
            _dfs_componente(grafo_t, v, visitado, componente)
            componentes.append(sorted(componente))

    componentes.sort(key=lambda c: (-len(c), c))
    return componentes


def es_fuertemente_conexo(grafo):
    """True si desde cualquier ubicacion se puede llegar a cualquier otra."""
    return len(kosaraju(grafo)) == 1
