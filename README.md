# 🎨 BMP Color Analyzer (32-Color Palette)

A lightweight Python tool that analyzes `.bmp` images and generates color distribution reports based on a fixed **32-color perceptual palette**.

For each image, it creates a `.txt` file with the same name, listing all 32 colors (in HEX) and the percentage of pixels that most closely match each color.

---

## 🧩 Features

- Reads all **.bmp** images in a given folder.  
- Maps every pixel to the **nearest color** in a predefined 32-color palette.  
- Produces a `.txt` report per image with 32 lines of output:
  ```
  HEX    percentage
  ```
- Ensures percentages always sum up to **100.00%** (rounded to two decimals).  
- Built with **NumPy** for fast vectorized computation.

---

## 🎯 Example Output

Example of the `.txt` file generated for `example.bmp`:

```
#FFFFFF    28.35
#ADD8E6    22.17
#000000    12.40
#87CEEB     9.02
#808080     6.44
#FFD700     5.18
#FF0000     3.76
#008000     2.68
#C8A2C8     1.35
#800020     0.65
... (remaining colors down to 0.00)
```

---

## 🛠️ Requirements

- Python **3.8+**
- Libraries:
  ```bash
  pip install pillow numpy
  ```

---

## 🚀 Usage

Run the script from the command line:

```bash
python WK_color_analyzer_32.py --folder "path/to/your/folder"
```

Try the included sample with `python WK_color_analyzer_32.py --folder example`. The legacy `--carpeta` option is also supported.

### Arguments
| Argument | Description | Default |
|-----------|--------------|----------|
| `--folder` | Folder containing `.bmp` images | *(required)* |
| `--ext` | Image file extension (e.g. `.png`, `.jpg`) | `.bmp` |

---

## 📁 Output

For each image (e.g., `photo.bmp`), a text file will be created in the same folder:

```
photo.bmp
photo.txt
```

Each `.txt` file lists the **32 colors** in the palette and the corresponding **percentage** of pixels.

---

## 🧠 Technical details

- Distance metric: **Euclidean distance in RGB space**  
- Palette: 32 perceptually chosen colors covering neutrals, warm, cool, and skin tones  
- File encoding: UTF-8  
- Guarantees 100% total coverage after rounding  

---

## 🧱 Project structure

```
.
├── WK_color_analyzer_32.py   # Main script
├── README.md                  # Documentation
└── example/
    └── sample.bmp
```

---

## 🎨 32-Color Palette Reference

| # | Color | HEX | Sample |
|--:|------------------|----------|----------------|
| 1 | White | `#FFFFFF` | ![#FFFFFF](https://placehold.co/20x20/FFFFFF/FFFFFF.png) |
| 2 | Very Light Gray | `#E0E0E0` | ![#E0E0E0](https://placehold.co/20x20/E0E0E0/E0E0E0.png) |
| 3 | Light Gray | `#B0B0B0` | ![#B0B0B0](https://placehold.co/20x20/B0B0B0/B0B0B0.png) |
| 4 | Medium Gray | `#808080` | ![#808080](https://placehold.co/20x20/808080/808080.png) |
| 5 | Dark Gray | `#404040` | ![#404040](https://placehold.co/20x20/404040/404040.png) |
| 6 | Black | `#000000` | ![#000000](https://placehold.co/20x20/000000/000000.png) |
| 7 | Light Brown | `#CD853F` | ![#CD853F](https://placehold.co/20x20/CD853F/CD853F.png) |
| 8 | Dark Brown | `#5C4033` | ![#5C4033](https://placehold.co/20x20/5C4033/5C4033.png) |
| 9 | Beige / Light Skin | `#F5DEB3` | ![#F5DEB3](https://placehold.co/20x20/F5DEB3/F5DEB3.png) |
| 10 | Medium Skin / Salmon | `#FFA07A` | ![#FFA07A](https://placehold.co/20x20/FFA07A/FFA07A.png) |
| 11 | Light Pink | `#FFC0CB` | ![#FFC0CB](https://placehold.co/20x20/FFC0CB/FFC0CB.png) |
| 12 | Red | `#FF0000` | ![#FF0000](https://placehold.co/20x20/FF0000/FF0000.png) |
| 13 | Dark Red | `#8B0000` | ![#8B0000](https://placehold.co/20x20/8B0000/8B0000.png) |
| 14 | Orange | `#FFA500` | ![#FFA500](https://placehold.co/20x20/FFA500/FFA500.png) |
| 15 | Light Yellow | `#FFFF99` | ![#FFFF99](https://placehold.co/20x20/FFFF99/FFFF99.png) |
| 16 | Yellow | `#FFFF00` | ![#FFFF00](https://placehold.co/20x20/FFFF00/FFFF00.png) |
| 17 | Gold | `#FFD700` | ![#FFD700](https://placehold.co/20x20/FFD700/FFD700.png) |
| 18 | Light Green | `#98FB98` | ![#98FB98](https://placehold.co/20x20/98FB98/98FB98.png) |
| 19 | Medium Green | `#008000` | ![#008000](https://placehold.co/20x20/008000/008000.png) |
| 20 | Dark Green | `#013220` | ![#013220](https://placehold.co/20x20/013220/013220.png) |
| 21 | Olive Green | `#808000` | ![#808000](https://placehold.co/20x20/808000/808000.png) |
| 22 | Light Turquoise | `#40E0D0` | ![#40E0D0](https://placehold.co/20x20/40E0D0/40E0D0.png) |
| 23 | Sky Blue | `#87CEEB` | ![#87CEEB](https://placehold.co/20x20/87CEEB/87CEEB.png) |
| 24 | Light Blue | `#ADD8E6` | ![#ADD8E6](https://placehold.co/20x20/ADD8E6/ADD8E6.png) |
| 25 | Blue | `#0000FF` | ![#0000FF](https://placehold.co/20x20/0000FF/0000FF.png) |
| 26 | Navy Blue | `#00008B` | ![#00008B](https://placehold.co/20x20/00008B/00008B.png) |
| 27 | Cyan | `#00FFFF` | ![#00FFFF](https://placehold.co/20x20/00FFFF/00FFFF.png) |
| 28 | Lavender | `#E6E6FA` | ![#E6E6FA](https://placehold.co/20x20/E6E6FA/E6E6FA.png) |
| 29 | Light Violet | `#C8A2C8` | ![#C8A2C8](https://placehold.co/20x20/C8A2C8/C8A2C8.png) |
| 30 | Violet / Purple | `#8A2BE2` | ![#8A2BE2](https://placehold.co/20x20/8A2BE2/8A2BE2.png) |
| 31 | Magenta / Fuchsia | `#FF00FF` | ![#FF00FF](https://placehold.co/20x20/FF00FF/FF00FF.png) |
| 32 | Burgundy / Wine | `#800020` | ![#800020](https://placehold.co/20x20/800020/800020.png) |

---

## 📜 License

This project is released under the **MIT License**.  
Feel free to use, modify, and distribute with attribution.

---

## 💬 Author

Developed by hebrego — 2025  
A minimal yet precise tool for digital image color analysis.
