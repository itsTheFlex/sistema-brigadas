"""
main.py - Demostracion en consola del Sistema Inteligente de Movilidad y
Atencion de Emergencias Urbanas.

Uso:
    python src/main.py              -> menu interactivo
    python src/main.py --todo       -> ejecuta todos los algoritmos y termina
    python src/main.py --escenario  -> muestra como cambia la solucion al cerrar calles
"""

import sys

from bfs import bfs, camino_bfs
from bipartito import es_bipartito, particion
from carga_datos import cargar_brigadas, cargar_grafo, cargar_incidentes
from dijkstra import INFINITO, ruta_mas_corta
from kosaraju import kosaraju
from sistema import (asignar_brigadas, cobertura_estaciones, red_fibra_optica,
                     validar_compatibilidad)


# ---------------------------------------------------------------------- #
# Utilidades de impresion
# ---------------------------------------------------------------------- #
def titulo(texto):
    print("\n" + "=" * 70)
    print("  " + texto)
    print("=" * 70)


def ruta_str(camino):
    """Convierte ['E1', 'C1', 'Z1'] en 'E1 -> C1 -> Z1'."""
    if not camino:
        return "(sin ruta)"
    return " -> ".join(camino)


def minutos(t):
    return "inalcanzable" if t in (None, INFINITO) else f"{t:g} min"


# ---------------------------------------------------------------------- #
# Cada opcion del menu
# ---------------------------------------------------------------------- #
def mostrar_datos(ctx):
    g = ctx["grafo"]
    titulo("DATOS CARGADOS Y CONSTRUCCION DEL GRAFO")
    print(f"Vertices (ubicaciones): {g.num_vertices()}")
    print(f"Calles (sin direccion): {len(g.aristas_no_dirigidas())}")
    print(f"Arcos dirigidos en la lista de adyacencia: {g.num_arcos()}")
    for tipo in ("estacion", "hospital", "zona", "cruce"):
        ids = g.vertices_de_tipo(tipo)
        print(f"  {tipo:9s} ({len(ids)}): " + ", ".join(f"{v} {g.nombre(v)}" for v in ids))
    print(f"Brigadas: {len(ctx['brigadas'])}   Incidentes activos: {len(ctx['incidentes'])}")
    print("\nLista de adyacencia (destino, minutos):")
    for v in g.vertices:
        print(f"  {v:3s}: " + ", ".join(f"{a.destino}({a.tiempo:g})" for a in g.vecinos(v)))


def opcion_bfs(ctx):
    g = ctx["grafo"]
    titulo("1) BFS - Cobertura de cada estacion de emergencia")
    for e, (nivel, no) in cobertura_estaciones(g).items():
        print(f"\n{e} {g.nombre(e)}: alcanza {len(nivel)} de {g.num_vertices()} ubicaciones")
        por_nivel = {}
        for v, k in nivel.items():
            por_nivel.setdefault(k, []).append(v)
        for k in sorted(por_nivel):
            print(f"   a {k} calle(s): {', '.join(sorted(por_nivel[k]))}")
        print("   NO alcanzables: " + (", ".join(no) if no else "ninguna"))
    _, _, padre = bfs(g, "E1")
    print("\nEjemplo: ruta con MENOS calles de E1 a Z3: " + ruta_str(camino_bfs(padre, "Z3")))


def opcion_kosaraju(ctx):
    g = ctx["grafo"]
    titulo("2) KOSARAJU - Componentes fuertemente conexas (calles de un sentido)")
    comps = kosaraju(g)
    print(f"Se encontraron {len(comps)} componente(s):")
    for k, c in enumerate(comps, 1):
        print(f"  C{k} ({len(c)} ubicaciones): {', '.join(c)}")
    if len(comps) == 1:
        print("Interpretacion: desde cualquier ubicacion se puede ir a cualquier otra y regresar.")
    else:
        print("Interpretacion: hay ubicaciones donde se puede entrar y NO salir (o al reves).")
        print("Una ambulancia que entre a una componente aislada no puede regresar al hospital.")


def opcion_dijkstra(ctx, origen=None, destino=None):
    g = ctx["grafo"]
    titulo("3) DIJKSTRA - Ruta mas rapida")
    if origen is None:
        origen = input("Origen (ej. E1): ").strip().upper()
        destino = input("Destino (ej. Z6): ").strip().upper()
    if origen not in g.vertices or destino not in g.vertices:
        print("Ubicacion no valida.")
        return
    t, camino = ruta_mas_corta(g, origen, destino)
    print(f"{origen} {g.nombre(origen)}  ->  {destino} {g.nombre(destino)}")
    print(f"Tiempo minimo: {minutos(t)}")
    print(f"Ruta: {ruta_str(camino)}")


def opcion_kruskal(ctx):
    g = ctx["grafo"]
    titulo("4) KRUSKAL - Red de fibra optica de costo minimo")
    r = red_fibra_optica(g)
    for c, u, v in r["arbol"]:
        print(f"  {u:3s} - {v:3s}  costo {c:g}")
    print(f"Conexiones elegidas: {len(r['arbol'])}  (n - 1 = {g.num_vertices() - 1})")
    print(f"Costo de la red minima: {r['costo']:g}  vs  cablear todas las calles: "
          f"{r['costo_todas_las_calles']:g}")
    print(f"Conecta toda la ciudad: {'SI' if r['conectado'] else 'NO (la ciudad esta partida)'}")
    print(f"La red de calles completa es arbol?  {r['verif_red_completa'][0]} - {r['verif_red_completa'][1]}")
    print(f"La red de fibra propuesta es arbol?  {r['verif_arbol'][0]} - {r['verif_arbol'][1]}")


def opcion_bipartito(ctx):
    g = ctx["grafo"]
    titulo("5) BIPARTITO - Validacion antes de asignar")
    ok, detalle, ady = validar_compatibilidad(ctx["brigadas"], ctx["incidentes"])
    if ok:
        a, b = particion(detalle)
        print("Grafo brigadas-incidentes: ES bipartito")
        print(f"  Lado 0: {', '.join(a)}\n  Lado 1: {', '.join(b)}")
    else:
        print(f"Grafo brigadas-incidentes: NO es bipartito (conflicto en {detalle})")
    print("Compatibilidades (que brigadas pueden atender cada incidente):")
    for inc in ctx["incidentes"]:
        opciones = sorted(ady[inc["id"]])
        print(f"  {inc['id']} ({inc['tipo']:8s}): {', '.join(opciones) if opciones else 'NINGUNA'}")
    ok2, det2 = es_bipartito(g.no_dirigido())
    print(f"\nComparacion - la red de calles es bipartita? {ok2}"
          + ("" if ok2 else f" (la calle {det2[0]}-{det2[1]} cierra un ciclo impar)"))


def opcion_hungaro(ctx):
    g = ctx["grafo"]
    titulo("6) HUNGARO - Asignacion brigada -> incidente con tiempo total minimo")
    asign, total = asignar_brigadas(g, ctx["brigadas"], ctx["incidentes"])
    sin = 0
    for a in asign:
        inc = a["incidente"]
        print(f"\n{inc['id']} {inc['descripcion']} [{inc['tipo']}] en {inc['zona']} {g.nombre(inc['zona'])}")
        if a["brigada"] is None:
            sin += 1
            print("   SIN BRIGADA: ninguna brigada compatible y disponible puede llegar.")
        else:
            b = a["brigada"]
            print(f"   Brigada: {b['id']} {b['nombre']} (base {b['base']}) - {minutos(a['tiempo'])}")
            print(f"   Ruta: {ruta_str(a['ruta'])}")
        print(f"   Hospital mas cercano: {a['hospital'] or 'NINGUNO ALCANZABLE'} "
              f"({minutos(a['tiempo_hospital'])}) {ruta_str(a['ruta_hospital'])}")
    cubiertos = len(asign) - sin
    print(f"\nIncidentes cubiertos: {cubiertos} de {len(asign)}   Tiempo total de respuesta: {total:g} min")
    if sin == 0 and len(ctx["brigadas"]) == len(asign):
        print("Es un pareo PERFECTO (todas las brigadas y todos los incidentes quedan cubiertos).")
    elif sin == 0:
        print("Todos los incidentes cubiertos; sobran brigadas libres (pareo que satura a los incidentes).")
    else:
        print("NO existe asignacion completa: faltan recursos para cubrir todas las zonas.")
    return asign, total


def ejecutar_todo(ctx):
    mostrar_datos(ctx)
    opcion_bfs(ctx)
    opcion_kosaraju(ctx)
    opcion_dijkstra(ctx, "E1", "Z6")
    opcion_kruskal(ctx)
    opcion_bipartito(ctx)
    opcion_hungaro(ctx)


def cerrar_calle(ctx, u=None, v=None, ambos=None):
    g = ctx["grafo"]
    if u is None:
        u = input("Cerrar calle desde (ej. C1): ").strip().upper()
        v = input("hasta (ej. C4): ").strip().upper()
        ambos = input("Cerrar ambos sentidos? (s/n): ").strip().lower() != "n"
    n = g.quitar_calle(u, v, ambos)
    print(f"Calle {u}-{v} cerrada ({n} arco(s) eliminados)." if n else "Esa calle no existe.")


def agregar_incidente(ctx):
    g = ctx["grafo"]
    zona = input("Zona del incidente (ej. Z3): ").strip().upper()
    if zona not in g.vertices:
        print("Zona no valida.")
        return
    tipo = input("Tipo (medico/incendio/rescate/quimico): ").strip().lower()
    nuevo = {"id": f"I{len(ctx['incidentes']) + 1}", "descripcion": "Incidente capturado",
             "zona": zona, "tipo": tipo}
    ctx["incidentes"].append(nuevo)
    print(f"Incidente {nuevo['id']} agregado.")


def escenario(ctx):
    """Muestra el ANTES y DESPUES cuando se modifican los datos de la ciudad."""
    titulo("ESCENARIO: obras y accidente cambian la ciudad")
    g = ctx["grafo"]
    antes_asig, antes_total = asignar_brigadas(g, ctx["brigadas"], ctx["incidentes"])
    antes_scc = kosaraju(g)
    antes_ruta = ruta_mas_corta(g, "E1", "Z6")

    print("Cambios:")
    print("  - Obra cierra la unica salida de Las Lomas (calle Z6 -> C7, un sentido).")
    print("  - Accidente bloquea el Blvd. Sur (calle C1 - C4, ambos sentidos).")
    g.quitar_calle("Z6", "C7", ambos_sentidos=False)
    g.quitar_calle("C1", "C4", ambos_sentidos=True)

    despues_asig, despues_total = asignar_brigadas(g, ctx["brigadas"], ctx["incidentes"])
    despues_scc = kosaraju(g)
    despues_ruta = ruta_mas_corta(g, "E1", "Z6")

    print(f"\nKosaraju: {len(antes_scc)} componente(s) -> {len(despues_scc)} componente(s)")
    for c in despues_scc:
        if len(c) < g.num_vertices():
            print(f"   componente: {', '.join(c)}")
    print("\nDijkstra E1 -> Z6:")
    print(f"   antes  : {minutos(antes_ruta[0])}  {ruta_str(antes_ruta[1])}")
    print(f"   despues: {minutos(despues_ruta[0])}  {ruta_str(despues_ruta[1])}")
    print("\nAsignacion (Hungaro):")
    print(f"   {'Incidente':10s}{'Antes':22s}{'Despues':22s}")
    for a, d in zip(antes_asig, despues_asig):
        fa = f"{a['brigada']['id']} {minutos(a['tiempo'])}" if a["brigada"] else "sin brigada"
        fd = f"{d['brigada']['id']} {minutos(d['tiempo'])}" if d["brigada"] else "sin brigada"
        print(f"   {a['incidente']['id']:10s}{fa:22s}{fd:22s}")
    print(f"   Tiempo total: {antes_total:g} min -> {despues_total:g} min")
    print("\nHospital mas cercano desde Las Lomas (Z6):")
    print(f"   antes  : {antes_asig[-1]['hospital']} ({minutos(antes_asig[-1]['tiempo_hospital'])})")
    print(f"   despues: {despues_asig[-1]['hospital'] or 'NINGUNO'} "
          f"({minutos(despues_asig[-1]['tiempo_hospital'])})")
    print("\nInterpretacion: la ambulancia aun puede ENTRAR a Las Lomas, pero ya no puede")
    print("salir hacia un hospital. Kosaraju lo detecta como componente aislada; la")
    print("mejora propuesta es habilitar Z6 -> C8 en doble sentido mientras dura la obra.")
    print("(Use la opcion 'Recargar datos' para volver a la ciudad original.)")


def recargar():
    return {"grafo": cargar_grafo(), "brigadas": cargar_brigadas(),
            "incidentes": cargar_incidentes()}


MENU = """
---------------- SISTEMA DE EMERGENCIAS URBANAS ----------------
 1. Ver datos cargados y lista de adyacencia
 2. BFS        - cobertura de las estaciones
 3. Kosaraju   - componentes fuertemente conexas
 4. Dijkstra   - ruta mas rapida entre dos ubicaciones
 5. Kruskal    - red de fibra optica de costo minimo
 6. Bipartito  - validar grafo brigadas-incidentes
 7. Hungaro    - asignar brigadas a incidentes
 8. Ejecutar todo
 9. Modificar datos: cerrar una calle
10. Modificar datos: agregar un incidente
11. Escenario de ejemplo (antes / despues)
12. Recargar datos originales desde /data
 0. Salir
"""


def main():
    ctx = recargar()
    if "--todo" in sys.argv:
        ejecutar_todo(ctx)
        return
    if "--escenario" in sys.argv:
        escenario(ctx)
        return
    acciones = {
        "1": mostrar_datos, "2": opcion_bfs, "3": opcion_kosaraju, "4": opcion_dijkstra,
        "5": opcion_kruskal, "6": opcion_bipartito, "7": opcion_hungaro,
        "8": ejecutar_todo, "9": cerrar_calle, "10": agregar_incidente, "11": escenario,
    }
    while True:
        print(MENU)
        op = input("Opcion: ").strip()
        if op == "0":
            break
        if op == "12":
            ctx = recargar()
            print("Datos recargados.")
        elif op in acciones:
            acciones[op](ctx)
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
