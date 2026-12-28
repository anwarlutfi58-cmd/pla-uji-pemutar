#!/usr/bin/env python3
"""Uji jaringan YouTube sungguhan dari komputer.

Mengambil jawaban cari musik InnerTube, player InnerTube,
dan Invidious dengan permintaan yang sama seperti
mesin-pemutar/youtube.nus, lalu menjalankan pengurai
Nusantara mesin itu terhadap jawaban aslinya. Nilai kunci
klien publik dan URL aliran tidak pernah dicetak; yang
dicetak hanya jumlah hasil, judul pertama, dan jenis
format aliran terpilih. Bukan bagian build CI.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from urllib.parse import urlparse

AKAR = os.path.dirname(os.path.abspath(__file__))


def baca_konstanta(nama):
    sumber = open(os.path.join(
        AKAR, "mesin-pemutar", "youtube.nus"),
        encoding="utf-8").read()
    return re.search(nama + r'\s*=\s*"([^"]+)"',
                     sumber).group(1)


KUNCI_WEB = baca_konstanta("YT_KUNCI_WEB")
KUNCI_ANDROID = baca_konstanta("YT_KUNCI_ANDROID")
SARING = baca_konstanta("YT_SARING_LAGU")
UA_WEB = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
          "AppleWebKit/537.36 (KHTML, like Gecko) "
          "Chrome/120.0.0.0 Safari/537.36")
UA_ANDROID = ("com.google.android.youtube/19.02.35 "
              "(Linux; U; Android 11) gzip")


def post(host, titik, kunci, badan, id_klien, versi, ua):
    url = ("https://%s/youtubei/v1/%s?key=%s&prettyPrint=false"
           % (host, titik, kunci))
    req = urllib.request.Request(
        url, data=json.dumps(badan).encode(),
        headers={"Content-Type": "application/json",
                 "User-Agent": ua,
                 "X-Youtube-Client-Name": id_klien,
                 "X-Youtube-Client-Version": versi,
                 "Origin": "https://" + host},
        method="POST")
    mulai = time.time()
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read(), time.time() - mulai


def badan_dasar(nama, versi, ua):
    return {"context": {
        "client": {"clientName": nama,
                   "clientVersion": versi, "userAgent": ua},
        "user": {"lockedSafetyMode": False},
        "request": {"useSsl": True}}}


def main():
    kata = sys.argv[1] if len(sys.argv) > 1 else "Separuh Aku NOAH"
    badan = badan_dasar("WEB_REMIX", "1.20240111.01.00", UA_WEB)
    badan["query"] = kata
    badan["params"] = SARING
    kode, data, dt = post("music.youtube.com", "search",
                          KUNCI_WEB, badan, "67",
                          "1.20240111.01.00", UA_WEB)
    open("/tmp/yt-music-search.json", "wb").write(data)
    print("cari musik HTTP %d, %d byte, %.1f detik"
          % (kode, len(data), dt))
    cocok = re.search(rb'"videoId":"([A-Za-z0-9_-]{11})"', data)
    if not cocok:
        print("tidak ada videoId di hasil cari")
        return 1
    vid = cocok.group(1).decode()
    print("videoId pertama:", vid)
    for nama, kunci, id_klien, versi, ua in (
            ("ANDROID", KUNCI_ANDROID, "3", "19.02.35",
             UA_ANDROID),
            ("WEB", KUNCI_WEB, "1", "2.20240111.01.00",
             UA_WEB)):
        klien = {"clientName": nama, "clientVersion": versi,
                 "userAgent": ua}
        if nama == "ANDROID":
            klien["androidSdkVersion"] = 30
        badan = {"context": {
                     "client": klien,
                     "user": {"lockedSafetyMode": False},
                     "request": {"useSsl": True}},
                 "videoId": vid,
                 "playbackContext": {
                     "contentPlaybackContext": {
                         "signatureTimestamp": 20073}},
                 "racyCheckOk": True, "contentCheckOk": True}
        try:
            kode, data, dt = post("www.youtube.com", "player",
                                  kunci, badan, id_klien,
                                  versi, ua)
            akar = json.loads(data)
            status = akar.get("playabilityStatus", {}).get(
                "status")
            format_audio = [
                f for f in akar.get("streamingData", {}).get(
                    "adaptiveFormats", [])
                if str(f.get("mimeType", "")).startswith(
                    "audio") and f.get("url")]
            print("player %s HTTP %d, status %s, format "
                  "audio %d" % (nama, kode, status,
                                len(format_audio)))
        except Exception as galat:
            print("player %s gagal: %s"
                  % (nama, type(galat).__name__))
    # Invidious dinamis lalu tetap, sama mesin Nusantara.
    instance = []
    try:
        req = urllib.request.Request(
            "https://api.invidious.io/instances.json",
            headers={"User-Agent": "PLA Player"})
        with urllib.request.urlopen(req, timeout=25) as r:
            for entri in json.loads(r.read()):
                info = entri[1]
                if info.get("type") == "https" and \
                        info.get("api"):
                    instance.append(info["uri"].rstrip("/"))
    except Exception as galat:
        print("daftar instance gagal:", type(galat).__name__)
    for tetap in ("https://yt.chocolatemoo53.com",
                  "https://inv.nadeko.net",
                  "https://invidious.nerdvpn.de",
                  "https://invidious.f5.si"):
        if tetap not in instance:
            instance.append(tetap)
    print("instance Invidious dicoba:", len(instance))
    aliran_ok = False
    for basis in instance:
        try:
            req = urllib.request.Request(
                "%s/api/v1/videos/%s?fields=adaptiveFormats"
                % (basis, vid),
                headers={"User-Agent": "PLA Player"})
            with urllib.request.urlopen(req, timeout=25) as r:
                data = r.read()
            akar = json.loads(data)
            format_audio = [
                f for f in akar.get("adaptiveFormats", [])
                if str(f.get("type", "")).startswith("audio")
                and f.get("url")]
            print("Invidious %s format audio %d"
                  % (urlparse(basis).hostname,
                     len(format_audio)))
            if format_audio:
                open("/tmp/yt-invidious-video.json",
                     "wb").write(data)
                aliran_ok = True
                break
        except Exception as galat:
            print("Invidious %s gagal: %s"
                  % (urlparse(basis).hostname,
                     type(galat).__name__))
    if not aliran_ok:
        print("aliran Invidious tidak didapat")
        return 1
    # Jalankan pengurai Nusantara mesin terhadap jawaban
    # asli di atas.
    uji = os.path.join(AKAR, "uji-nyata-sementara.nus")
    with open(uji, "w", encoding="utf-8") as f:
        f.write(UJI_NUSANTARA)
    try:
        subprocess.run(
            ["gcc", "-O2", "-DLANGKAH_MAKS=4000000000L",
             "-o", "/tmp/uji_host",
             os.path.join(AKAR, "jalur-pertama", "runtime",
                          "vm.c"),
             os.path.join(AKAR, "jalur-pertama", "runtime",
                          "uji_host.c"), "-lm"],
            check=True)
        subprocess.run(
            [sys.executable,
             os.path.join(AKAR, "jalur-pertama", "kompiler",
                          "nusantara.py"),
             "compile", uji, "/tmp/uji-nyata.nbc"],
            check=True, cwd=AKAR)
        hasil = subprocess.run(["/tmp/uji_host",
                                "/tmp/uji-nyata.nbc"],
                               check=True, capture_output=True,
                               text=True)
        print(hasil.stdout)
    finally:
        if os.path.exists(uji):
            os.remove(uji)
    return 0


UJI_NUSANTARA = r'''
fungsi kode_byte(huruf) {
    isi tabel = " !\"#$%&'()*+,-./0123456789:;<=>?@" +
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`" +
        "abcdefghijklmnopqrstuvwxyz{|}~"
    isi i = 0
    selama i < panjang(tabel) {
        jika potong_teks(tabel, i, i + 1) == huruf {
            kembali 32 + i
        }
        i = i + 1
    }
    kembali 63
}
fungsi mentah_http(url, metode, badan, kepala) {
    jika mengandung(url, "music.youtube.com") {
        kembali baca_berkas("/tmp/yt-music-search.json")
    }
    jika mengandung(url, "/player") {
        kembali "{\"playabilityStatus\":{\"status\":\"UNPLAYABLE\"}}"
    }
    jika mengandung(url, "api.invidious.io") {
        kembali "[[\"x\",{\"type\":\"https\",\"api\":true,\"uri\":\"https://yt.chocolatemoo53.com\"}]]"
    }
    jika mengandung(url, "/api/v1/videos/") {
        kembali baca_berkas("/tmp/yt-invidious-video.json")
    }
    kembali ""
}
masukkan "mesin-pemutar/youtube.nus"
fungsi utama() {
    isi hasil = mesin_cari_youtube("uji")
    cetak("Nusantara sumber cari", hasil[1], "jumlah",
          panjang(hasil[0]))
    cetak("Nusantara pertama", hasil[0][0][1], "|",
          hasil[0][0][2], "| durasi", hasil[0][0][3])
    isi aliran = mesin_aliran_youtube(hasil[0][0][0])
    jika aliran == kosong {
        cetak("Nusantara aliran KOSONG")
    } kalau tidak {
        cetak("Nusantara aliran", aliran[3], aliran[1],
              "bitrate", aliran[2], "panjang url",
              panjang(aliran[0]))
    }
}
'''

if __name__ == "__main__":
    sys.exit(main())
