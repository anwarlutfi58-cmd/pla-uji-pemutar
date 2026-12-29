#!/usr/bin/env python3
"""Render bukti layar PlaUjiPemutar dari panggilan gambar
sungguhan rekam-layar.nus (LATAR/TEKS/TEBAL/KOTAK/BULAT),
meniru pembungkus teks jembatan Android. Bukan tangkapan
HP: huruf Noto Sans komputer, gambar lagu kotak kosong.
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEBAR, TINGGI = 1080, 2400
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_TEBAL = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def bungkus(teks, maks):
    if maks < 1:
        maks = 1
    hasil, baris = [], ""
    for kata in teks.split(" "):
        while len(kata) > maks:
            if baris:
                hasil.append(baris)
                baris = ""
            hasil.append(kata[:maks])
            kata = kata[maks:]
        if not baris:
            baris = kata
        elif len(baris) + 1 + len(kata) <= maks:
            baris += " " + kata
        else:
            hasil.append(baris)
            baris = kata
    if baris or not hasil:
        hasil.append(baris)
    return hasil


def gambar_teks(draw, x, y, ukuran, teks, warna, tebal):
    if ukuran < 8:
        ukuran = 8
    tersedia = LEBAR - x - LEBAR * 0.04
    maks = int(tersedia / (ukuran * 0.5))
    if len(teks) * ukuran * 0.5 <= LEBAR - x:
        maks = max(1, len(teks))
    font = ImageFont.truetype(FONT_TEBAL if tebal else FONT,
                              int(round(ukuran)))
    yy = y
    for baris in bungkus(teks, maks):
        draw.text((x, yy), baris, font=font, fill=warna)
        yy += ukuran * 1.2


def render(nama, perintah):
    img = Image.new("RGB", (LEBAR, TINGGI), (15, 15, 15))
    draw = ImageDraw.Draw(img)
    klip = None
    lapisan = None
    gambar_lapisan = None
    for baris in perintah:
        bagian = baris.split(" ")
        jenis = bagian[0]
        if jenis == "KLIP":
            klip = tuple(float(v) for v in bagian[1:5])
            lapisan = Image.new("RGBA", (LEBAR, TINGGI),
                                (0, 0, 0, 0))
            gambar_lapisan = ImageDraw.Draw(lapisan)
            draw = gambar_lapisan
            continue
        if jenis == "KLIP_LEPAS":
            if klip is not None and lapisan is not None:
                x, y, l, t = klip
                kotak = (max(0, int(x)), max(0, int(y)),
                         min(LEBAR, int(x + l)),
                         min(TINGGI, int(y + t)))
                img.paste(lapisan.crop(kotak), kotak[:2],
                          lapisan.crop(kotak))
            klip = lapisan = gambar_lapisan = None
            draw = ImageDraw.Draw(img)
            continue
        if jenis == "LATAR":
            r, g, b = (int(float(v)) for v in bagian[1:4])
            draw.rectangle([0, 0, LEBAR, TINGGI], fill=(r, g, b))
        elif jenis in ("TEKS", "TEBAL"):
            x, y, ukuran = (float(v) for v in bagian[1:4])
            r, g, b = (int(float(v)) for v in bagian[4:7])
            teks = baris.split(" ", 7)[7] if len(bagian) > 7 else ""
            gambar_teks(draw, x, y, ukuran, teks, (r, g, b),
                        jenis == "TEBAL")
        elif jenis == "KOTAK":
            x, y, l, t = (float(v) for v in bagian[1:5])
            r, g, b = (int(float(v)) for v in bagian[5:8])
            draw.rectangle([x, y, x + l, y + t], fill=(r, g, b))
        elif jenis == "BULAT":
            x, y, l, t, sudut = (float(v) for v in bagian[1:6])
            r, g, b = (int(float(v)) for v in bagian[6:9])
            if l > 0 and t > 0:
                rad = max(0, min(sudut, l / 2, t / 2))
                draw.rounded_rectangle([x, y, x + l, y + t],
                                       radius=rad, fill=(r, g, b))
    keluar = os.path.join(AKAR, "bukti-layar", nama + ".png")
    img.save(keluar)
    print("bukti", keluar)
    return img


def main():
    subprocess.run(
        [sys.executable,
         os.path.join(AKAR, "jalur-pertama", "kompiler",
                      "nusantara.py"),
         "compile", os.path.join(AKAR, "rekam-layar.nus"),
         "/tmp/rekam-layar.nbc"], check=True)
    hasil = subprocess.run(["/tmp/uji_host", "/tmp/rekam-layar.nbc"],
                           check=True, capture_output=True,
                           text=True)
    layar, nama, perintah = {}, None, []
    for baris in hasil.stdout.splitlines():
        if baris.startswith("LAYAR "):
            if nama:
                layar[nama] = perintah
            nama, perintah = baris[6:].strip(), []
        elif nama and baris.split(" ")[0] in (
                "LATAR", "TEKS", "TEBAL", "KOTAK", "BULAT",
                "KLIP", "KLIP_LEPAS"):
            perintah.append(baris)
    if nama:
        layar[nama] = perintah
    gambar = {n: render(n, p) for n, p in layar.items()}
    # Gabungan: semua layar diperkecil berdampingan.
    kecil = [(n, im.resize((360, 800))) for n, im in gambar.items()]
    gab = Image.new("RGB", (360 * len(kecil), 800), (0, 0, 0))
    for i, (_, im) in enumerate(kecil):
        gab.paste(im, (360 * i, 0))
    gab.save(os.path.join(AKAR, "bukti-layar", "gabungan.png"))
    print("layar:", ", ".join(gambar))
    return 0


if __name__ == "__main__":
    sys.exit(main())
