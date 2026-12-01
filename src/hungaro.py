"""
ALGORITMO 6 - Algoritmo Hungaro (Asignacion de costo minimo)

Problema que resuelve en la ciudad:
    Hay n incidentes y m brigadas. Cada brigada puede atender a lo mas un
    incidente y cada incidente necesita una brigada. El costo de mandar la
    brigada j al incidente i es el TIEMPO de traslado (calculado con Dijkstra).
    Si la brigada no tiene la capacidad requerida, el costo es PROHIBIDO.
    Buscamos la asignacion que cubra los incidentes con el MENOR tiempo total.

Diferencias importantes (lo pide el proyecto):
    * Pareo maximo   : cubrir el mayor numero de incidentes, sin importar costos.
    * Pareo perfecto : cada incidente Y cada brigada quedan cubiertos (n = m).
    * Asignacion de costo minimo (este algoritmo): entre todas las formas de
      cubrir los incidentes, la de menor suma de costos.

Idea (version con "potenciales"):
    Se agregan los incidentes uno a uno. Para cada nuevo incidente se busca un
    CAMINO DE AUMENTO (camino alternante) usando solo aristas "ajustadas"
    (costo reducido = 0). Si no existe, se ajustan los potenciales u (filas) y
    v (columnas) en la minima cantidad delta para que aparezca una nueva arista
    ajustada. Los potenciales cumplen siempre u[i] + v[j] <= costo[i][j], y al
    final las aristas usadas cumplen la igualdad, lo que garantiza el optimo.

Complejidad: O(n^2 * m) tiempo (O(n^3) si la matriz es cuadrada), O(n * m) memoria.
"""

INFINITO = float("inf")
PROHIBIDO = 10 ** 9   # costo "imposible": brigada incompatible o zona inalcanzable


def hungaro(costos):
    """
    costos : matriz n x m (lista de listas); filas = incidentes, columnas = brigadas.
             Usar PROHIBIDO para parejas no permitidas.

    Devuelve (asignacion, costo_total):
        asignacion[i] = columna asignada a la fila i, o None si la fila no pudo
                        cubrirse con un costo permitido.
        costo_total   = suma de los costos de las parejas validas.
    """
    n = len(costos)
    if n == 0:
        return [], 0
    m = len(costos[0])

    # Si hay mas incidentes que brigadas se agregan brigadas "ficticias"
    # con costo PROHIBIDO: los incidentes que caigan ahi quedan sin cubrir.
    columnas_reales = m
    if n > m:
        costos = [fila + [PROHIBIDO] * (n - m) for fila in costos]
        m = n

    # Arreglos indexados desde 1 (la posicion 0 es un auxiliar).
    u = [0] * (n + 1)          # potencial de cada fila
    v = [0] * (m + 1)          # potencial de cada columna
    p = [0] * (m + 1)          # p[j] = fila asignada a la columna j (0 = libre)
    camino = [0] * (m + 1)     # columna anterior en el camino alternante

    for i in range(1, n + 1):
        # Se intenta asignar la fila i. Se empieza desde la columna ficticia 0.
        p[0] = i
        j0 = 0
        minv = [INFINITO] * (m + 1)    # menor costo reducido para llegar a cada columna
        usado = [False] * (m + 1)
        while True:
            usado[j0] = True
            i0 = p[j0]
            delta = INFINITO
            j1 = 0
            for j in range(1, m + 1):
                if not usado[j]:
                    reducido = costos[i0 - 1][j - 1] - u[i0] - v[j]
                    if reducido < minv[j]:
                        minv[j] = reducido
                        camino[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            # Ajuste de potenciales: aparece al menos una arista ajustada nueva
            for j in range(m + 1):
                if usado[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:          # columna libre: encontramos camino de aumento
                break
        # Invertir el camino alternante (aumentar el pareo en 1)
        while True:
            j1 = camino[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break

    asignacion = [None] * n
    costo_total = 0
    for j in range(1, m + 1):
        i = p[j]
        if i == 0:
            continue
        c = costos[i - 1][j - 1]
        if j <= columnas_reales and c < PROHIBIDO:
            asignacion[i - 1] = j - 1
            costo_total += c
    return asignacion, costo_total
