import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

CLI = Path(__file__).resolve().parents[1] / "WK_color_analyzer_32.py"
sys.path.insert(0, str(CLI.parent))
from WK_color_analyzer_32 import PALETTE_HEX


class PaletteCliTests(unittest.TestCase):
    def test_exact_palette_colors_and_black_white_mix(self):
        self.assertEqual(len(set(PALETTE_HEX)), 32)
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            for index, color in enumerate(PALETTE_HEX):
                Image.new("RGB", (1, 1), color).save(folder / f"solid-{index:02}.bmp")
            mixed = Image.new("RGB", (2, 1))
            mixed.putdata([(0, 0, 0), (255, 255, 255)])
            mixed.save(folder / "mixed.bmp")

            def image_hashes():
                return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in folder.glob("*.bmp")}

            original_hashes = image_hashes()
            result = subprocess.run(
                [sys.executable, str(CLI), "--folder", str(folder)],
                capture_output=True, text=True, check=True,
            )
            self.assertEqual(result.stderr, "")
            self.assertEqual(image_hashes(), original_hashes)
            self.assertEqual(len(list(folder.glob("*.txt"))), 33)

            def report(name):
                lines = (folder / f"{name}.txt").read_text(encoding="utf-8").splitlines()
                self.assertEqual(len(lines), 32)
                for line in lines:
                    self.assertRegex(line, r"^#[0-9A-F]{6}\t[0-9]+\.[0-9]{2}$")
                rows = dict(line.split("\t") for line in lines)
                self.assertEqual(list(rows), PALETTE_HEX)
                return {color: value for color, value in rows.items() if value != "0.00"}

            for index, color in enumerate(PALETTE_HEX):
                with self.subTest(color=color):
                    self.assertEqual(report(f"solid-{index:02}"), {color: "100.00"})
            with self.subTest(image="mixed"):
                self.assertEqual(report("mixed"), {"#000000": "50.00", "#FFFFFF": "50.00"})


if __name__ == "__main__":
    unittest.main()
