"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story (at most 1000 characters) to /output/entry.txt.
The story is in Indonesian: a boy who paints over the cracks in his
bedroom wall discovers the wall is painting back.
"""

import os

STORY = (
    "Setiap sore, Raka mengecat retakan di dinding kamarnya. Tembok flat tua itu "
    "retak lagi setiap pagi, dan setiap pagi retakan itu membentuk gambar baru: "
    "burung, sepeda, sebuah pintu.\n"
    "\n"
    "Pagi ini, gambar itu adalah seorang perempuan berambut panjang, memegang "
    "payung kuning, persis ibu yang pergi sepuluh tahun lalu.\n"
    "\n"
    "Raka mundur selangkah. Kuasnya jatuh ke lantai. Lalu ia memungut kuas itu, "
    "dan mengecat di bawahnya sebuah tangan kecil yang menggenggam tangan "
    "perempuan itu.\n"
    "\n"
    "Esok pagi, retakan itu membentuk satu gambar terakhir: tangan kecil itu, kini "
    "besar, sedang menggenggam payung kuning itu sendiri.\n"
    "\n"
    "Raka tersenyum. Ia tidak lagi mengecat retakan itu."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
