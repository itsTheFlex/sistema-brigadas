# Casos de prueba y resultados esperados

Ejecutar: `python -m unittest discover -s tests -v` → **24 pruebas, todas OK**.

| Algoritmo | Sencillo (a mano) | Del proyecto | Caso límite | Sin solución |
|-----------|-------------------|--------------|-------------|--------------|
| BFS | A-B, A-C, B-D → niveles A0 B1 C1 D2 | Cada estación alcanza las 20 ubicaciones; E1→Z1 a 2 calles | Vértice aislado solo se alcanza a sí mismo | A→B de un sentido: desde B no se llega a A |
| Kosaraju | A→B→C→A, C→D → {A,B,C}, {D} | Ciudad = 1 componente; al cerrar Z6→C7, Z6 queda sola | Un solo vértice = 1 componente | Cadena A→B→C: 3 componentes de 1 |
| Dijkstra | A-B 1, B-C 2, A-C 5 → A-B-C = 3 | E1→Z6 = 17 min (E1-C1-C4-C8-Z6); hospital más cercano a Z3 = H3, 3 min | Origen = destino → 0; peso negativo → error | Sin calle hacia C → infinito, sin ruta |
| Kruskal | Triángulo 1,2,3 → costo 3 | 19 conexiones, costo 199, es árbol; la red completa no lo es | Costos empatados; un vértice | Dos sectores separados → bosque, no hay árbol |
| Bipartito | Cuadrado A-B-C-D → {A,C} / {B,D} | Grafo brigadas–incidentes es bipartito | Grafo vacío / vértices sueltos | Triángulo y red de calles (ciclo impar) |
| Húngaro | Matriz 3×3 → [1,0,2], costo 5 | 6 incidentes cubiertos, 64 min, I3→B6 | 3 incidentes y 2 brigadas → uno sin cubrir | 2 fugas químicas y 1 unidad Hazmat → una queda sin brigada |
