# Análisis de complejidad (Big-O)

Notación: **V** = número de ubicaciones (vértices), **E** = número de arcos/calles,
**n** = número de incidentes, **m** = número de brigadas.
Datos del proyecto: V = 20, E = 30 calles (56 arcos dirigidos), n = 6, m = 7.

## 1. BFS
- Tiempo: **O(V + E)** · Espacio: **O(V)**
- n = V + E: cada vértice entra a la cola una sola vez y cada arco se revisa una sola vez.
- Memoria: la cola (`deque`) y los diccionarios `nivel` y `padre`, uno por vértice.
- Si la ciudad duplica su tamaño, el tiempo crece de forma lineal (aprox. el doble).

## 2. Kosaraju (SCC)
- Tiempo: **O(V + E)** · Espacio: **O(V + E)**
- Hace dos DFS (cada una O(V + E)) y construye el grafo transpuesto (O(V + E)).
- Memoria: el grafo transpuesto, la pila de finalización, el conjunto de visitados y la pila de recursión.
- Crece de forma lineal; en grafos muy grandes la recursión podría agotar la pila (se puede hacer iterativa).

## 3. Dijkstra (con heap binario)
- Tiempo: **O((V + E) log V)** · Espacio: **O(V + E)** en el peor caso del heap
- Cada vértice se saca del heap una vez; cada relajación puede insertar en el heap (costo log V).
- Memoria: diccionarios `dist` y `previo` (O(V)) y el heap con entradas pendientes.
- Requiere pesos ≥ 0 (los tiempos lo cumplen); Bellman-Ford sería O(V·E) y Floyd-Warshall O(V³).
- En el sistema se ejecuta una vez por estación base: O(k·(V + E) log V), con k = 3 estaciones.

## 4. Kruskal + verificación de árbol
- Tiempo: **O(E log E)** · Espacio: **O(V + E)**
- Lo que domina es ordenar las aristas por costo; Union-Find cuesta casi O(1) por operación (α(V)).
- Memoria: la lista ordenada de aristas y los arreglos `padre` y `rango` de Union-Find.
- `es_arbol` es O(V + E): cuenta aristas, detecta ciclos y comprueba conectividad con Union-Find.

## 5. Verificación bipartita (coloreo con BFS)
- Tiempo: **O(V + E)** · Espacio: **O(V)**
- Recorre cada componente con BFS; cada arista se revisa para comparar colores.
- Memoria: el diccionario `color` y la cola.
- En el grafo de compatibilidad V = n + m y E ≤ n·m, así que es O(n·m) en el peor caso.

## 6. Algoritmo Húngaro
- Tiempo: **O(n² · m)** (O(n³) si la matriz es cuadrada) · Espacio: **O(n · m)**
- Por cada incidente se busca un camino de aumento; cada paso recorre las m columnas y hay a lo más n pasos.
- Memoria: la matriz de costos n×m y los arreglos de potenciales `u`, `v`, `p`, `camino`, `minv`.
- Con 10 veces más incidentes el tiempo crece ~1000 veces; aun así es mucho mejor que probar todas las permutaciones (n!).
- La matriz de costos se llena con Dijkstra: el costo total del módulo es O(k·(V + E) log V + n²·m).
