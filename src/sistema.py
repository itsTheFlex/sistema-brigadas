"""
sistema.py - Aplicacion integral: conecta los 6 algoritmos para atender la ciudad.

Flujo del sistema:
    1) BFS        -> que ubicaciones alcanza cada estacion (cobertura).
    2) Kosaraju   -> grupos de calles con ida y vuelta (detecta zonas "trampa").
    3) Dijkstra   -> tiempo minimo de cada base a cada incidente y al hospital.
    4) Kruskal    -> red de fibra optica de costo minimo entre todas las ubicaciones.
    5) Bipartito  -> valida el grafo brigadas-incidentes antes de asignar.
    6) Hungaro    -> asigna una brigada distinta a cada incidente con tiempo total minimo,
                     usando como costos los tiempos que calculo Dijkstra.
"""

from bfs import bfs
from bipartito import es_bipartito
from dijkstra import INFINITO, dijkstra, mas_cercano, reconstruir_camino
from hungaro import PROHIBIDO, hungaro
from kruskal import es_arbol, kruskal


def cobertura_estaciones(grafo):
    """{estacion: (alcanzados, no_alcanzados)} usando BFS desde cada estacion."""
    resultado = {}
    for e in grafo.vertices_de_tipo("estacion"):
        _, nivel, _ = bfs(grafo, e)
        no = sorted(v for v in grafo.vertices if v not in nivel)
        resultado[e] = (nivel, no)
    return resultado


def grafo_compatibilidad(brigadas, incidentes):
    """Grafo NO dirigido brigada <-> incidente, si la brigada puede atender ese tipo."""
    ady = {b["id"]: set() for b in brigadas}
    ady.update({i["id"]: set() for i in incidentes})
    for b in brigadas:
        for inc in incidentes:
            if inc["tipo"] in b["capacidades"]:
                ady[b["id"]].add(inc["id"])
                ady[inc["id"]].add(b["id"])
    return ady


def matriz_tiempos(grafo, brigadas, incidentes):
    """
    costos[i][j] = minutos de la base de la brigada j a la zona del incidente i,
                   o PROHIBIDO si la brigada no es compatible o no hay ruta.
    rutas[(i, j)] = lista de vertices de la ruta.
    Se corre un solo Dijkstra por cada estacion base distinta.
    """
    por_base = {}
    for b in brigadas:
        if b["base"] not in por_base:
            por_base[b["base"]] = dijkstra(grafo, b["base"])
    costos, rutas = [], {}
    for i, inc in enumerate(incidentes):
        fila = []
        for j, b in enumerate(brigadas):
            dist, previo = por_base[b["base"]]
            t = dist[inc["zona"]]
            if inc["tipo"] not in b["capacidades"] or t == INFINITO:
                fila.append(PROHIBIDO)
            else:
                fila.append(t)
                rutas[(i, j)] = reconstruir_camino(previo, b["base"], inc["zona"])
        costos.append(fila)
    return costos, rutas


def asignar_brigadas(grafo, brigadas, incidentes):
    """
    Devuelve (asignaciones, tiempo_total). Cada asignacion es un dict con:
        incidente, brigada (o None), tiempo, ruta, hospital, tiempo_hospital, ruta_hospital
    """
    costos, rutas = matriz_tiempos(grafo, brigadas, incidentes)
    asignacion, total = hungaro(costos)
    hospitales = grafo.vertices_de_tipo("hospital")
    salida = []
    for i, j in enumerate(asignacion):
        inc = incidentes[i]
        h, th, rh = mas_cercano(grafo, inc["zona"], hospitales)
        salida.append({
            "incidente": inc,
            "brigada": brigadas[j] if j is not None else None,
            "tiempo": costos[i][j] if j is not None else None,
            "ruta": rutas.get((i, j)) if j is not None else None,
            "hospital": h, "tiempo_hospital": th, "ruta_hospital": rh,
        })
    return salida, total


def red_fibra_optica(grafo):
    """Kruskal sobre todas las ubicaciones + verificacion de que el resultado es arbol."""
    aristas = grafo.aristas_no_dirigidas()
    arbol, costo, conectado = kruskal(grafo.vertices, aristas)
    costo_total_red = sum(c for c, _, _ in aristas)
    return {
        "arbol": arbol,
        "costo": costo,
        "conectado": conectado,
        "costo_todas_las_calles": costo_total_red,
        "verif_red_completa": es_arbol(grafo.vertices, aristas),
        "verif_arbol": es_arbol(grafo.vertices, arbol),
    }


def validar_compatibilidad(brigadas, incidentes):
    """Bipartito sobre el grafo de compatibilidad. Devuelve (ok, detalle, ady)."""
    ady = grafo_compatibilidad(brigadas, incidentes)
    ok, detalle = es_bipartito(ady)
    return ok, detalle, ady
