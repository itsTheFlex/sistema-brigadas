# Modelado de la ciudad y datos

## Modelo
- **Vértices (20):** 3 estaciones (E1–E3), 3 hospitales (H1–H3), 6 zonas de atención (Z1–Z6), 8 cruces (C1–C8).
- **Aristas (30 calles):** 26 de doble sentido y 4 de un solo sentido (C6→Z3, Z5→C2, C8→Z6, Z6→C7).
- **Pesos:** `tiempo_min` (minutos de traslado, lo usan Dijkstra y el Húngaro) y `costo_fibra`
  (miles de pesos por instalar fibra óptica en esa calle, lo usa Kruskal).
- **Tipo de grafo:** dirigido y ponderado, porque existen calles de un solo sentido. Para la red de fibra
  y la verificación de árbol se usa la versión **no dirigida** (el cable no tiene sentido de circulación).
- **Estructura:** lista de adyacencia. La ciudad es un grafo disperso (30 calles contra 400 celdas de una
  matriz 20×20), así que ocupa O(V + E) memoria y recorrer los vecinos es más rápido.

## Recursos
- **7 brigadas** con distintas capacidades (`medico`, `incendio`, `rescate`, `quimico`) y una estación base.
  Restricción: solo B6 puede atender incidentes químicos; cada brigada atiende a lo más un incidente.
- **6 incidentes simulados**, uno por zona, de distintos tipos.

## Origen de los datos
Los datos son **simulados** con características realistas: la ciudad se dividió en sectores
(Centro, Norte, Sur, Oriente, Poniente) unidos por un periférico; los tiempos se estimaron entre
2 y 9 minutos según la distancia aproximada, y el costo de fibra es proporcional a la longitud de la calle.
Las calles de un solo sentido se colocaron a propósito para poder analizar la conectividad con Kosaraju.

## Archivos (`/data`)
| Archivo | Columnas |
|---------|----------|
| `ubicaciones.csv` | id, nombre, tipo, sector |
| `calles.csv` | origen, destino, tiempo_min, costo_fibra, sentido (`doble`/`uno`) |
| `brigadas.csv` | id, nombre, base, capacidades (separadas con `\|`) |
| `incidentes.csv` | id, descripcion, zona, tipo |
