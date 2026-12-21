"""Guarda los datos de Card (1995) en datos/card.csv.

Fuente: paquete `wooldridge` de PyPI (datos del libro de Wooldridge,
Introductory Econometrics), conjunto CARD, que viene del artículo de
Card (1995). Se corre desde la raíz del repositorio:

    python datos/descargar_datos.py
"""
from pathlib import Path

import wooldridge

destino = Path(__file__).resolve().parent / "card.csv"
datos = wooldridge.data("card")
datos.to_csv(destino, index=False)
print(f"Guardado {destino.name}: {datos.shape[0]} filas, {datos.shape[1]} columnas")
