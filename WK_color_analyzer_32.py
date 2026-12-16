#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Analyze images using a 32-color palette and write a text report for each image.

Usage:
    python WK_color_analyzer_32.py --folder "path/to/folder"

Requirements: pip install pillow numpy
"""
import argparse
import os
import sys
from PIL import Image
import numpy as np

# 32-color palette (name, hex value, optional group)
PALETTE_32 = [
    ("White", "#FFFFFF", "Neutral"),
    ("Very light gray", "#E0E0E0", "Neutral"),
    ("Light gray", "#B0B0B0", "Neutral"),
    ("Medium gray", "#808080", "Neutral"),
    ("Dark gray", "#404040", "Neutral"),
    ("Black", "#000000", "Neutral"),
    ("Light brown", "#CD853F", "Earth"),
    ("Dark brown", "#5C4033", "Earth"),
    ("Beige / light skin", "#F5DEB3", "Skin"),
    ("Medium skin / salmon", "#FFA07A", "Skin"),
    ("Light pink", "#FFC0CB", "Skin"),
    ("Red", "#FF0000", "Warm"),
    ("Dark red", "#8B0000", "Warm"),
    ("Orange", "#FFA500", "Warm"),
    ("Light yellow", "#FFFF99", "Warm"),
    ("Yellow", "#FFFF00", "Warm"),
    ("Gold", "#FFD700", "Warm"),
    ("Light green", "#98FB98", "Cool"),
    ("Medium green", "#008000", "Cool"),
    ("Dark green", "#013220", "Cool"),
    ("Olive green", "#808000", "Earth"),
    ("Light turquoise", "#40E0D0", "Cool"),
    ("Sky blue", "#87CEEB", "Cool"),
    ("Light blue", "#ADD8E6", "Cool"),
    ("Blue", "#0000FF", "Cool"),
    ("Navy blue", "#00008B", "Cool"),
    ("Cyan", "#00FFFF", "Cool"),
    ("Lavender", "#E6E6FA", "Soft cool"),
    ("Light violet", "#C8A2C8", "Cool"),
    ("Violet / purple", "#8A2BE2", "Intense cool"),
    ("Magenta / fuchsia", "#FF00FF", "Strong warm"),
    ("Burgundy / wine", "#800020", "Dark warm"),
]

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

# Palette RGB values (32 x 3) for vectorized distance calculations
PALETTE_RGB = np.array([hex_to_rgb(hx) for _, hx, _ in PALETTE_32], dtype=np.int16)
PALETTE_HEX = [hx for _, hx, _ in PALETTE_32]

def map_pixels_to_palette(image_path):
    """Load an image and map each pixel to the nearest palette color in RGB space."""
    with Image.open(image_path) as im:
        im = im.convert('RGB')  # Ensure RGB
        arr = np.array(im, dtype=np.int16)  # (H, W, 3)
    
    h, w, _ = arr.shape
    pixels = arr.reshape(-1, 3)  # (N, 3)

    # Calculate squared distances: (N, 1, 3) - (1, 32, 3) -> (N, 32, 3)
    dif = pixels[:, None, :] - PALETTE_RGB[None, :, :]
    dist2 = np.multiply(dif, dif, dtype=np.int32).sum(axis=2)  # (N, 32)
    idx_min = np.argmin(dist2, axis=1)  # Index of the nearest color for each pixel (N,)

    # Count pixels per color
    counts = np.bincount(idx_min, minlength=len(PALETTE_32)).astype(np.int64)
    total = counts.sum()
    if total == 0:
        percentages = np.zeros(len(PALETTE_32), dtype=np.float64)
    else:
        percentages = (counts / total) * 100.0

    # Adjust rounding so percentages sum to 100.00
    rounded_percentages = np.round(percentages, 2)
    diff = 100.00 - rounded_percentages.sum()
    if abs(diff) >= 0.01:
        max_idx = np.argmax(rounded_percentages)
        rounded_percentages[max_idx] = np.round(rounded_percentages[max_idx] + diff, 2)
    return rounded_percentages

def write_text_report(img_path, percentages):
    base, ext = os.path.splitext(img_path)
    out_path = base + ".txt"
    with open(out_path, 'w', encoding='utf-8') as f:
        for hx, p in zip(PALETTE_HEX, percentages):
            f.write(f"{hx}\t{p:.2f}\n")
    return out_path

def main():
    parser = argparse.ArgumentParser(description="Map image colors to a 32-color palette and generate text reports.")
    parser.add_argument("--folder", "--carpeta", dest="folder", type=str, required=True, help="Path to the folder containing images")
    parser.add_argument("--ext", type=str, default=".bmp", help="Image extension to process (default: .bmp)")
    args = parser.parse_args()

    folder = args.folder
    ext = args.ext.lower()

    if not os.path.isdir(folder):
        print(f"ERROR: The path is not a valid folder: {folder}", file=sys.stderr)
        sys.exit(1)

    files = [os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(ext)]
    if not files:
        print(f"No files with extension {ext} were found in {folder}.")
        sys.exit(0)

    print(f"Processing {len(files)} file(s) with extension {ext} in: {folder}")
    for img_path in files:
        try:
            percentages = map_pixels_to_palette(img_path)
            out_path = write_text_report(img_path, percentages)
            print(f"OK: {os.path.basename(img_path)} -> {os.path.basename(out_path)}")
        except Exception as e:
            print(f"ERROR processing {img_path}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
