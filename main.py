"""One Perfect Dish: Soto Ayam Lamongan, evolved entry.

Writes the recipe entry to /output/entry.txt (UTF-8).
Stdlib only, no network, no dynamic code.
"""

import os

RECIPE_TEXT = """Soto Ayam Lamongan (Jawa Timur)
Bahan: 1 ayam kampung (1 kg), 2 L air, 8 bawang merah, 5 bawang putih, 3 cm kunyit dibakar, 4 kemiri sangrai, 1 sdt ketumbar, 1/2 sdt merica, 2 sereh memar, 3 daun jeruk, 2 daun salam, 2 sdt garam. Pelengkap: 50 g suwun, 100 g taoge, 2 telur rebus, koya (6 kerupuk udang + bawang putih goreng tumbuk), sambal rawit, jeruk nipis, kecap manis.
1) Rebus ayam 40 menit api kecil sampai empuk ditusuk garpu; goreng hingga kulit kering, suwir. Simpan kaldunya.
2) Tumis bumbu halus dengan sereh, daun jeruk, salam 6 menit api sedang sampai minyak memisah dan kunyit tak langu.
3) Tuang bumbu ke kaldu, masak 15 menit api kecil; koreksi garam. Rendam suwun 5 menit air panas, seduh taoge 30 detik.
4) Tata suwun, taoge, ayam suwir, telur; siram kuah mendidih, tabur koya tebal, sambal rawit, kecap, perasan jeruk nipis.
Kuah kuning keemasan wangi kunyit bakar, koya udang lumer gurih, suwun kenyal, pedas rawit menyusul — soto kaki lima Lamongan bikin mangkuk kedua wajib."""

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    """Write the recipe text to path as UTF-8 with exactly one trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.rstrip("\n") + "\n")


def main():
    write_entry(OUTPUT_PATH, RECIPE_TEXT)


if __name__ == "__main__":
    main()
