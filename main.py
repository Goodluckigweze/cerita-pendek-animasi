"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story (at most 1000 characters) to /output/entry.txt.
The story is in Indonesian: a boy who paints over the cracks in his
bedroom wall discovers the wall is painting back -- and the final image
turns the painting around: his lost mother is shown painting a crack on
her own wall, with a small boy who looks like him inside it.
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
    "Esok pagi, retakan itu membentuk satu gambar terakhir. Bukan tangan kecil itu. "
    "Perempuan itu sedang mengecat retakan di dindingnya sendiri, dan di dalam "
    "retakan itu, seorang anak kecil yang mirip Raka sedang mengecat retakan di "
    "dindingnya.\n"
    "\n"
    "Raka menatap gambar itu lama. Lalu ia mencelupkan kuasnya dan mengecat sebuah "
    "pintu kecil di samping perempuan itu. Ia meletakkan kuasnya di lantai, duduk "
    "di depan pintu itu, dan menunggu.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
