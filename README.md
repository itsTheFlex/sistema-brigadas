# Sistema Inteligente de Movilidad y Atención de Emergencias Urbanas

Proyecto final de **Estructuras Computacionales Avanzadas** (ICI, Agosto–Diciembre 2026).

La ciudad se modela como un **grafo dirigido y ponderado** (lista de adyacencia):
los vértices son ubicaciones (estaciones, hospitales, zonas de atención y cruces) y las
aristas son calles con dos pesos: **tiempo de traslado** (minutos) y **costo de instalar fibra óptica**.
Hay calles de doble sentido y de un solo sentido.

## Algoritmos implementados (equipo de 3 → N = 3 × 2 = 6)

| # | Algoritmo | Tema del curso | Qué resuelve en la ciudad | Archivo |
|---|-----------|----------------|---------------------------|---------|
| 1 | BFS | Recorridos | Qué ubicaciones alcanza cada estación y a cuántas calles | `src/bfs.py` |
| 2 | Kosaraju | Componentes fuertemente conexas | Zonas donde se puede entrar pero no salir por calles de un sentido | `src/kosaraju.py` |
| 3 | Dijkstra | Caminos más cortos | Ruta más rápida base → incidente → hospital | `src/dijkstra.py` |
| 4 | Kruskal + verificación de árbol | Árbol de expansión mínima / árboles | Red de fibra óptica de costo mínimo; verifica que sea árbol | `src/kruskal.py` |
| 5 | Bipartito (coloreo BFS) | Grafos bipartitos | Valida el grafo brigadas–incidentes antes de asignar | `src/bipartito.py` |
| 6 | Húngaro | Pareos / asignación con costos | Asigna una brigada distinta a cada incidente con tiempo total mínimo | `src/hungaro.py` |

`src/sistema.py` une los algoritmos (aplicación integral): **Dijkstra** calcula los tiempos que usa
el **Húngaro** como costos; **Bipartito** valida el grafo de compatibilidad; **BFS** y **Kosaraju**
revisan la conectividad antes de mandar unidades.

## Estructura

```
src/      código fuente (grafo, carga de datos, 6 algoritmos, sistema integral, demo)
tests/    24 pruebas (4 por algoritmo: sencilla, del proyecto, caso límite, sin solución)
data/     ubicaciones.csv, calles.csv, brigadas.csv, incidentes.csv
docs/     complejidad, modelo y datos, salida de ejemplo de la demo
```

## Requisitos

- Python 3.8 o superior. **No requiere librerías externas** (solo `csv`, `heapq`, `collections`, `unittest`).

## Ejecución

```bash
python src/main.py              # menú interactivo
python src/main.py --todo       # corre los 6 algoritmos de una vez
python src/main.py --escenario  # muestra el ANTES/DESPUÉS al cerrar calles
python -m unittest discover -s tests -v   # corre las 24 pruebas
```

(En Windows puede ser `py` en lugar de `python`.)

## Ejemplo de uso

```
$ python src/main.py --escenario
Kosaraju: 1 componente(s) -> 2 componente(s)
Dijkstra E1 -> Z6:
   antes  : 17 min  E1 -> C1 -> C4 -> C8 -> Z6
   despues: 18 min  E1 -> C1 -> C5 -> C8 -> Z6
Hospital mas cercano desde Las Lomas (Z6):
   antes  : H3 (11 min)
   despues: NINGUNO (inalcanzable)
```

## Modificar los datos

Los datos están en `/data` y se pueden editar con Excel o cualquier editor de texto.
También desde el menú: opción 9 (cerrar una calle), 10 (agregar incidente) y 12 (recargar datos).

## Integrantes

| Integrante | Responsabilidad |
|------------|-----------------|
| Osvaldo | Programación de algoritmos, pruebas y demo |
| Diego | Documentación |
| Juan José | Documentación |

**Tecnologías:** Python 3, unittest, Git/GitHub.
