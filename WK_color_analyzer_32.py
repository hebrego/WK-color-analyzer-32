#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analizador de colores (32 colores) para imágenes BMP en una carpeta.

Uso:
    python analizador_colores_32.py --carpeta "RUTA/A/CARPETA"
    # Opcional: --ext ".bmp" (por si deseas cambiar extensión en el futuro)

Salida:
    Por cada imagen *.bmp se crea un archivo .txt con el mismo nombre en la misma carpeta.
    El .txt contiene una línea por cada color de la paleta (32 en total):
        HEX\tporcentaje
    donde "porcentaje" es el % de píxeles mapeados a ese color (0 a 100 con 2 decimales).
Requisitos:
    pip install pillow numpy
"""
import argparse
import os
import sys
from PIL import Image
import numpy as np

# Paleta de 32 colores (Nombre, HEX, Grupo opcional no usado en cálculo)
PALETA_32 = [
    ("Blanco", "#FFFFFF", "Neutro"),
    ("Gris muy claro", "#E0E0E0", "Neutro"),
    ("Gris claro", "#B0B0B0", "Neutro"),
    ("Gris medio", "#808080", "Neutro"),
    ("Gris oscuro", "#404040", "Neutro"),
    ("Negro", "#000000", "Neutro"),
    ("Marrón claro", "#CD853F", "Tierra"),
    ("Marrón oscuro", "#5C4033", "Tierra"),
    ("Beige / piel claro", "#F5DEB3", "Piel"),
    ("Piel media / salmón", "#FFA07A", "Piel"),
    ("Rosa claro", "#FFC0CB", "Piel"),
    ("Rojo", "#FF0000", "Cálido"),
    ("Rojo oscuro", "#8B0000", "Cálido"),
    ("Naranja", "#FFA500", "Cálido"),
    ("Amarillo claro", "#FFFF99", "Cálido"),
    ("Amarillo", "#FFFF00", "Cálido"),
    ("Dorado", "#FFD700", "Cálido"),
    ("Verde claro", "#98FB98", "Frío"),
    ("Verde medio", "#008000", "Frío"),
    ("Verde oscuro", "#013220", "Frío"),
    ("Verde oliva", "#808000", "Tierra"),
    ("Turquesa claro", "#40E0D0", "Frío"),
    ("Azul celeste", "#87CEEB", "Frío"),
    ("Azul claro", "#ADD8E6", "Frío"),
    ("Azul medio", "#0000FF", "Frío"),
    ("Azul oscuro / Marino", "#00008B", "Frío"),
    ("Cian", "#00FFFF", "Frío"),
    ("Lavanda", "#E6E6FA", "Frío suave"),
    ("Violeta claro", "#C8A2C8", "Frío"),
    ("Violeta / Púrpura", "#8A2BE2", "Frío intenso"),
    ("Magenta / Fucsia", "#FF00FF", "Cálido fuerte"),
    ("Borgoña / Vino", "#800020", "Cálido oscuro"),
]

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

# Matriz (32 x 3) con los RGB de la paleta para vectorizar distancias
PALETA_RGB = np.array([hex_to_rgb(hx) for _, hx, _ in PALETA_32], dtype=np.int16)
PALETA_HEX = [hx for _, hx, _ in PALETA_32]

def map_pixels_to_palette(image_path):
    """Carga la imagen, convierte a RGB y mapea cada píxel al color más cercano de la paleta (distancia Euclidiana RGB)."""
    with Image.open(image_path) as im:
        im = im.convert('RGB')  # Asegurar RGB
        arr = np.array(im, dtype=np.int16)  # (H, W, 3)
    
    h, w, _ = arr.shape
    pixels = arr.reshape(-1, 3)  # (N, 3)

    # Calcular distancia al cuadrado de cada pixel a cada color de la paleta: (N, 1, 3) - (1, 32, 3) -> (N, 32, 3)
    dif = pixels[:, None, :] - PALETA_RGB[None, :, :]
    dist2 = np.multiply(dif, dif, dtype=np.int32).sum(axis=2)  # (N, 32)
    idx_min = np.argmin(dist2, axis=1)  # Índice del color más cercano para cada pixel (N,)

    # Conteo por color
    counts = np.bincount(idx_min, minlength=len(PALETA_32)).astype(np.int64)
    total = counts.sum()
    if total == 0:
        porcentajes = np.zeros(len(PALETA_32), dtype=np.float64)
    else:
        porcentajes = (counts / total) * 100.0

    # Ajuste numérico para que sumen 100.00 con dos decimales
    porcentajes_red = np.round(porcentajes, 2)
    diff = 100.00 - porcentajes_red.sum()
    if abs(diff) >= 0.01:
        max_idx = np.argmax(porcentajes_red)
        porcentajes_red[max_idx] = np.round(porcentajes_red[max_idx] + diff, 2)
    return porcentajes_red

def escribir_reporte_txt(img_path, porcentajes):
    base, ext = os.path.splitext(img_path)
    out_path = base + ".txt"
    with open(out_path, 'w', encoding='utf-8') as f:
        for hx, p in zip(PALETA_HEX, porcentajes):
            f.write(f"{hx}\t{p:.2f}\n")
    return out_path

def main():
    parser = argparse.ArgumentParser(description="Mapea colores de imágenes BMP a una paleta de 32 colores y genera reportes .txt.")
    parser.add_argument("--carpeta", type=str, required=True, help="Ruta a la carpeta con imágenes .bmp")
    parser.add_argument("--ext", type=str, default=".bmp", help="Extensión a procesar (default: .bmp)")
    args = parser.parse_args()

    carpeta = args.carpeta
    ext = args.ext.lower()

    if not os.path.isdir(carpeta):
        print(f"ERROR: La ruta no es una carpeta válida: {carpeta}", file=sys.stderr)
        sys.exit(1)

    archivos = [os.path.join(carpeta, f) for f in os.listdir(carpeta) if f.lower().endswith(ext)]
    if not archivos:
        print(f"No se encontraron archivos con extensión {ext} en {carpeta}.")
        sys.exit(0)

    print(f"Procesando {len(archivos)} archivo(s) con extensión {ext} en: {carpeta}")
    for img_path in archivos:
        try:
            porcentajes = map_pixels_to_palette(img_path)
            out_path = escribir_reporte_txt(img_path, porcentajes)
            print(f"OK: {os.path.basename(img_path)} -> {os.path.basename(out_path)}")
        except Exception as e:
            print(f"ERROR con {img_path}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
