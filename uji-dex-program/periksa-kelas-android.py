#!/usr/bin/env python3
"""Periksa setiap deskriptor kelas Android yang dirujuk
sumber jembatan benar-benar ada di android.jar publik.

Akar layar hitam uji-v0.10 (29 Des 2026): jembatan
memanggil Landroid/graphics/PathParser; yang tidak ada
(yang publik AndroidX, rangka Android
android.util.PathParser tersembunyi). Pemeriksa verifier
jenis tidak menangkapnya karena kelas tak dikenal
dianggap Object; di HP ia melempar NoClassDefFoundError
saat ikon pertama digambar. Pemeriksa ini menutup celah
itu di komputer sebelum APK dikirim.

Pakai: python3 periksa-kelas-android.py <android.jar>
Keluar 0 bila semua kelas ada, 1 bila ada yang hilang.
"""
import os
import re
import sys
import zipfile

AKAR = os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))
FOLDER = ["jembatan-dex", "mesin-pemutar", "runtime-dex",
          "runtime-nusantara", "pemutar-app"]
POLA = re.compile(r'"(L[a-zA-Z0-9/$]+/[a-zA-Z0-9/$]+;)"')


def main():
    if len(sys.argv) < 2:
        print("pakai: periksa-kelas-android.py "
              "<android.jar>")
        return 2
    jar = zipfile.ZipFile(sys.argv[1])
    ada = set(jar.namelist())
    dirujuk = {}
    for folder in FOLDER:
        jalan = os.path.join(AKAR, folder)
        for nama in sorted(os.listdir(jalan)):
            if not nama.endswith(".nus"):
                continue
            teks = open(os.path.join(jalan, nama),
                        encoding="utf-8").read()
            # Buang komentar baris supaya contoh di
            # komentar tidak ikut diperiksa.
            teks = "\n".join(
                baris.split("//")[0]
                for baris in teks.splitlines())
            for cocok in POLA.findall(teks):
                if cocok.startswith("L{paket}"):
                    continue
                if cocok.startswith("Lid/pla"):
                    continue
                dirujuk.setdefault(cocok, []).append(
                    folder + "/" + nama)
    hilang = []
    for desk in sorted(dirujuk):
        if desk[1:-1] + ".class" not in ada:
            hilang.append(desk)
    print("kelas Android dirujuk: %d" % len(dirujuk))
    for desk in hilang:
        print("TIDAK ADA di android.jar publik: %s "
              "(dirujuk %s)" % (desk,
                                ", ".join(sorted(
                                    set(dirujuk[desk])))))
    if hilang:
        print("periksa kelas Android: GAGAL %d kelas "
              "tidak ada" % len(hilang))
        return 1
    print("periksa kelas Android: semua ada")
    return 0


if __name__ == "__main__":
    sys.exit(main())
