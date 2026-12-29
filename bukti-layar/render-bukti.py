#!/usr/bin/env python3
"""Render bukti layar PlaUjiPemutar dari panggilan gambar
sungguhan rekam-layar.nus (LATAR/TEKS/TEBAL/KOTAK/BULAT),
meniru pembungkus teks jembatan Android. Bukan tangkapan
HP: huruf Noto Sans komputer, gambar lagu kotak kosong.
"""
import os
import re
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


JALUR_IKON = {
    "rumah": "M10,20v-6h4v6h5v-8h3L12,3 2,12h3v8z",
    "riwayat": "M12,2C6.5,2 2,6.5 2,12s4.5,10 10,10 10,-4.5 10,-10S17.5,2 12,2zM12.5,7H11v6l5.2,3.1 0.8,-1.2 -4.5,-2.7V7z",
    "hati": "M12,21.35l-1.45,-1.32C5.4,15.36 2,12.28 2,8.5 2,5.42 4.42,3 7.5,3c1.74,0 3.41,0.81 4.5,2.09C13.09,3.81 14.76,3 16.5,3 19.58,3 22,5.42 22,8.5c0,3.78 -3.4,6.86 -8.55,11.54L12,21.35z",
    "unduhan": "M19,9h-4V3H9v6H5l7,7 7,-7zM5,18v2h14v-2H5z",
    "pengaturan": "M22.7,19l-9.1,-9.1c0.9,-2.3 0.4,-5 -1.5,-6.9c-2,-2 -5,-2.4 -7.4,-1.3L9,6 6,9 1.6,4.7C0.4,7.1 0.9,10.1 2.9,12.1c1.9,1.9 4.6,2.4 6.9,1.5l9.1,9.1c0.4,0.4 1,0.4 1.4,0l2.3,-2.3c0.5,-0.4 0.5,-1.1 0.1,-1.4z",
    "putar": "M8,5v14l11,-7z",
    "jeda": "M6,19h4L10,5L6,5v14zM14,5v14h4L18,5h-4z",
    "berikutnya": "M6,18l8.5,-6L6,6v12zM16,6h2v12h-2z",
    "sebelumnya": "M6,6h2v12L6,18zM18,6l-8.5,6L18,18z",
}

def gambar_jalur(draw, x, y, ukuran, nama, warna):
    if nama == "riwayat":
        draw.ellipse([x, y, x + ukuran, y + ukuran], fill=warna)
        return
    data = JALUR_IKON.get(nama, "")
    token = re.findall(r"[MLHVCSZmlhvcs z]|[-+]?\d*\.?\d+", data)
    # tokenisasi ulang sederhana: huruf perintah + angka
    token = re.findall(r"[A-Za-z]|[-+]?(?:\d+\.?\d*|\.\d+)", data)
    i = 0; cx = cy = sx = sy = 0.0; perintah = ""
    def angka():
        nonlocal i; v = float(token[i]); i += 1; return v
    def titik(px, py):
        return (x + px * ukuran / 24, y + py * ukuran / 24)
    poligon = []
    def selesai():
        if len(poligon) > 2:
            draw.polygon(poligon, fill=warna)
        poligon.clear()
    while i < len(token):
        if token[i].isalpha():
            perintah = token[i]; i += 1
            if perintah in "Zz":
                selesai(); cx, cy = sx, sy; continue
        rel = perintah.islower(); cmd = perintah.upper()
        if cmd == "M":
            px, py = angka(), angka()
            if rel: px += cx; py += cy
            selesai(); cx, cy = sx, sy = px, py
            poligon.append(titik(cx, cy)); perintah = "l" if rel else "L"
        elif cmd == "L":
            px, py = angka(), angka()
            if rel: px += cx; py += cy
            cx, cy = px, py; poligon.append(titik(cx, cy))
        elif cmd == "H":
            px = angka(); cx = cx + px if rel else px
            poligon.append(titik(cx, cy))
        elif cmd == "V":
            py = angka(); cy = cy + py if rel else py
            poligon.append(titik(cx, cy))
        elif cmd in ("C", "S"):
            if cmd == "C":
                x1, y1, x2, y2, px, py = [angka() for _ in range(6)]
            else:
                x1, y1 = cx, cy
                x2, y2, px, py = [angka() for _ in range(4)]
            if rel:
                x1 += cx; y1 += cy; x2 += cx; y2 += cy; px += cx; py += cy
            for t in [j / 16 for j in range(1, 17)]:
                mt = 1 - t
                bx = mt**3*cx + 3*mt*mt*t*x1 + 3*mt*t*t*x2 + t**3*px
                by = mt**3*cy + 3*mt*mt*t*y1 + 3*mt*t*t*y2 + t**3*py
                poligon.append(titik(bx, by))
            cx, cy = px, py
        else:
            i += 1
    selesai()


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
        elif jenis == "JALUR":
            x, y, ukuran = (float(v) for v in bagian[1:4])
            r, g, b = (int(float(v)) for v in bagian[4:7])
            gambar_jalur(draw, x, y, ukuran, bagian[7], (r, g, b))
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
                "LATAR", "TEKS", "TEBAL", "KOTAK", "BULAT", "JALUR",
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
