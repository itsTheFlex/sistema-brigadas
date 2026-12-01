# Guía rápida para la defensa (10 de diciembre)

## Cómo explicar el flujo en 30 segundos
"Cargamos la ciudad desde CSV a una lista de adyacencia. Con **BFS** vemos qué cubre cada estación,
con **Kosaraju** detectamos zonas atrapadas por calles de un sentido, con **Dijkstra** calculamos los
minutos de cada base a cada incidente, **Bipartito** valida que brigadas e incidentes formen dos lados,
y el **Húngaro** usa esos minutos para asignar una brigada distinta a cada incidente con el menor tiempo
total. Aparte, **Kruskal** propone la red de fibra más barata entre todas las instalaciones."

## Funciones principales (para "navega el código")
| Archivo | Función | Estructura de datos clave |
|---------|---------|---------------------------|
| `grafo.py` | `agregar_calle`, `quitar_calle`, `transpuesto` | dict de listas (lista de adyacencia) |
| `bfs.py` | `bfs` | `deque` (cola FIFO) |
| `kosaraju.py` | `kosaraju`, `_dfs_orden`, `_dfs_componente` | pila de finalización + grafo transpuesto |
| `dijkstra.py` | `dijkstra`, `reconstruir_camino` | `heapq` (cola de prioridad) |
| `kruskal.py` | `kruskal`, `UnionFind`, `es_arbol` | Union-Find (conjuntos disjuntos) |
| `bipartito.py` | `es_bipartito` | dict de colores + cola |
| `hungaro.py` | `hungaro` | matriz de costos + potenciales `u`, `v` |
| `sistema.py` | `asignar_brigadas`, `red_fibra_optica` | une todo |

## Cambios que puede pedir el profesor y dónde hacerlos
- **Cerrar una calle:** menú opción 9, o borrar la fila en `data/calles.csv`.
- **Cambiar un tiempo:** editar `tiempo_min` en `calles.csv` y recargar (opción 12).
- **Volver una calle de un sentido:** cambiar `doble` por `uno` en `calles.csv` → mirar Kosaraju.
- **Agregar un incidente:** opción 10, o una fila en `incidentes.csv`.
- **Quitar una brigada:** borrar su fila en `brigadas.csv` → el Húngaro puede dejar incidentes sin cubrir.

## Limitaciones (pregunta segura)
- Dijkstra no funciona con pesos negativos (por eso lanza `ValueError`); usaría Bellman-Ford.
- Kosaraju es recursivo: con grafos enormes podría agotar la pila; se puede hacer iterativo.
- El Húngaro asume que una brigada atiende un solo incidente; no considera capacidad múltiple.
- Los tiempos son fijos; no modelan tráfico según la hora.

## Casos especiales ya manejados
- Ubicación que no existe → `ValueError` en BFS y Dijkstra.
- Destino inalcanzable → distancia `inf` y ruta `None`.
- Más incidentes que brigadas → columnas ficticias; los incidentes sobrantes quedan "SIN BRIGADA".
- Ciudad partida → Kruskal devuelve un bosque y `conectado = False`.

## Pareo máximo vs perfecto vs costo mínimo
- **Máximo:** cubrir el mayor número de incidentes.
- **Perfecto:** todos los vértices de ambos lados cubiertos (requiere n = m).
- **Costo mínimo (Húngaro):** de todas las asignaciones completas, la de menor suma de minutos.
Con 6 incidentes y 7 brigadas nuestro resultado satura a todos los incidentes pero no es perfecto (sobra una brigada).
