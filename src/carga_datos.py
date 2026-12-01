"""
carga_datos.py - Lee los archivos CSV de /data y construye el grafo de la ciudad.

Archivos:
  ubicaciones.csv : id, nombre, tipo (estacion|hospital|zona|cruce), sector
  calles.csv      : origen, destino, tiempo_min, costo_fibra, sentido (doble|uno)
  brigadas.csv    : id, nombre, base (id de estacion), capacidades (ej. "medico|rescate")
  incidentes.csv  : id, descripcion, zona (id de vertice), tipo (ej. "incendio")
"""

import csv
import os

from grafo import Grafo

CARPETA_DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def _leer_csv(nombre_archivo, carpeta):
    ruta = os.path.join(carpeta, nombre_archivo)
    with open(ruta, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cargar_grafo(carpeta=CARPETA_DATOS):
    """Construye el Grafo a partir de ubicaciones.csv y calles.csv."""
    g = Grafo()
    for fila in _leer_csv("ubicaciones.csv", carpeta):
        g.agregar_vertice(fila["id"], fila["nombre"], fila["tipo"], fila["sector"])
    for fila in _leer_csv("calles.csv", carpeta):
        g.agregar_calle(
            fila["origen"],
            fila["destino"],
            tiempo=float(fila["tiempo_min"]),
            costo=float(fila["costo_fibra"]),
            doble_sentido=(fila["sentido"].strip().lower() == "doble"),
        )
    return g


def cargar_brigadas(carpeta=CARPETA_DATOS):
    """Lista de brigadas: [{'id','nombre','base','capacidades': set(...)}, ...]"""
    brigadas = []
    for fila in _leer_csv("brigadas.csv", carpeta):
        brigadas.append({
            "id": fila["id"],
            "nombre": fila["nombre"],
            "base": fila["base"],
            "capacidades": set(fila["capacidades"].split("|")),
        })
    return brigadas


def cargar_incidentes(carpeta=CARPETA_DATOS):
    """Lista de incidentes: [{'id','descripcion','zona','tipo'}, ...]"""
    return _leer_csv("incidentes.csv", carpeta)
