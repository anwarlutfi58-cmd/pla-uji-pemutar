#!/usr/bin/env python3
"""Bangun PlaUjiPemutar dengan pengemas Bahasa Nusantara.

Penyusun Nusantara mengompilasi program pemutar dan
pengemas; pengemas membuat manifest biner izin INTERNET saja,
ZIP sejajar, tanda tangan v1+v2 kunci PLA resmi. APK
tanpa pustaka asli (.so): DEX dari bangun-dex-apk.py,
program bytecode assets/program.nbc dijalankan VM
Nusantara di dalam DEX.

Kunci tanda tangan: di GitHub Actions dari secrets repo
(PLA_KEYSTORE_FILE berkas p12 sementara hasil decode
PLA_KEYSTORE_BASE64, PLA_KEYSTORE_PASSWORD). Di komputer
Mawar boleh dari brankas lokal. Nilai rahasia tidak
pernah dicetak atau dimasukkan ke repo. Sidik jari
sertifikat wajib cocok kunci PLA resmi, kalau tidak
APK tidak dibangun.

Contoh:
  python3 bangun-dex-apk.py
  python3 bangun-pengemas-nusantara.py 2 0.2-uji \\
      --dex dist/classes-ujipemutar.dex \\
      --keluaran PlaUjiPemutar-uji-v0.1.apk
"""
import hashlib
import os
import subprocess
import sys
import tempfile

AKAR = os.path.dirname(os.path.abspath(__file__))
BRANKAS = os.path.expanduser("~/workspace/pla-game-signing")
SIDIK_RESmi = ("3C:F4:FF:F1:73:AF:5E:17:D9:F3:18:F3:B8:71:E0:56:"
               "22:7B:A1:CA:BA:54:3F:EF:25:E7:A3:51:E1:13:C2:8F")


def baca_sandi_brankas():
    with open(os.path.join(BRANKAS, "sandi.properties"),
              encoding="utf-8") as f:
        for baris in f:
            baris = baris.strip()
            if not baris or baris.startswith("#"):
                continue
            for pemisah in ("=", ":"):
                if pemisah in baris:
                    kunci, nilai = baris.split(pemisah, 1)
                    if "pass" in kunci.lower() or \
                            "sandi" in kunci.lower():
                        return nilai.strip()
                    break
    raise SystemExit("sandi kunci tidak ditemukan di brankas")


def jalankan(perintah, env=None, cwd=None):
    hasil = subprocess.run(perintah, env=env, cwd=cwd,
                           capture_output=True, text=True)
    if hasil.returncode != 0:
        raise SystemExit("perintah gagal: %s\n%s%s"
                         % (perintah[0], hasil.stdout[-800:],
                            hasil.stderr[-500:]))
    return hasil.stdout


def ambil_opsi(argumen, nama):
    if nama not in argumen:
        return None
    indeks = argumen.index(nama)
    if indeks + 1 >= len(argumen):
        raise SystemExit("pilihan %s butuh nilai jalur" % nama)
    nilai = argumen[indeks + 1]
    del argumen[indeks:indeks + 2]
    return nilai


def main():
    argumen = list(sys.argv[1:])
    if "--tanpa-pustaka-asli" in argumen:
        argumen.remove("--tanpa-pustaka-asli")
    dex_pilihan = ambil_opsi(argumen, "--dex")
    dex = os.path.abspath(dex_pilihan) if dex_pilihan else \
        os.path.join(AKAR, "dist", "classes-ujipemutar.dex")
    keluar_pilihan = ambil_opsi(argumen, "--keluaran")
    keluar = os.path.abspath(keluar_pilihan) if \
        keluar_pilihan else os.path.join(
            AKAR, "PlaUjiPemutar-uji-v0.2.apk")
    versi_code = int(argumen[0]) if argumen else 1
    versi_nama = argumen[1] if len(argumen) > 1 else "0.2-uji"
    if not os.path.isfile(dex):
        raise SystemExit("DEX tidak ditemukan: %s "
                         "(jalankan bangun-dex-apk.py dulu)"
                         % dex)
    p12 = os.environ.get("PLA_KEYSTORE_FILE") or \
        os.path.join(BRANKAS, "kunci.p12")
    sandi = os.environ.get("PLA_KEYSTORE_PASSWORD") or \
        baca_sandi_brankas()
    if not os.path.isfile(p12):
        raise SystemExit("berkas kunci tanda tangan tidak ada")
    env = dict(os.environ)
    env["PLA_SANDI_SEMENTARA"] = sandi
    os.makedirs(os.path.join(AKAR, "dist"), exist_ok=True)
    with tempfile.TemporaryDirectory(
            prefix="pla-pengemas-", dir="/tmp") as folder:
        os.chmod(folder, 0o700)
        kunci_pem = os.path.join(folder, "kunci.pem")
        sertifikat_pem = os.path.join(folder, "sertifikat.pem")
        jalankan(["openssl", "pkcs12", "-legacy", "-in", p12,
                  "-passin", "env:PLA_SANDI_SEMENTARA",
                  "-nocerts", "-nodes", "-out", kunci_pem], env)
        jalankan(["openssl", "pkcs12", "-legacy", "-in", p12,
                  "-passin", "env:PLA_SANDI_SEMENTARA",
                  "-clcerts", "-nokeys",
                  "-out", sertifikat_pem], env)
        der_jalur = os.path.join(folder, "sertifikat.der")
        jalankan(["openssl", "x509", "-in", sertifikat_pem,
                  "-outform", "DER", "-out", der_jalur], env)
        with open(der_jalur, "rb") as f:
            sidik = hashlib.sha256(f.read()).hexdigest().upper()
        sidik_kolon = ":".join(
            sidik[i:i + 2] for i in range(0, len(sidik), 2))
        if sidik_kolon != SIDIK_RESmi:
            raise SystemExit(
                "sidik jari sertifikat bukan kunci PLA resmi, "
                "APK tidak dibangun")
        print("Sidik jari sertifikat cocok kunci PLA resmi.")

        vm = os.path.join(folder, "uji_host")
        jalankan(["gcc", "-O2", "-DLANGKAH_MAKS=4000000000L",
                  "-o", vm,
                  os.path.join(AKAR, "jalur-pertama", "runtime",
                               "vm.c"),
                  os.path.join(AKAR, "jalur-pertama", "runtime",
                               "uji_host.c"), "-lm"], env)
        penyusun_nbc = os.path.join(folder, "penyusun.nbc")
        jalankan([sys.executable,
                  os.path.join(AKAR, "jalur-pertama", "kompiler",
                               "nusantara.py"),
                  "compile",
                  os.path.join(AKAR, "penyusun", "penyusun.nus"),
                  penyusun_nbc], env)

        def kompilasi_nusantara(sumber, keluar_nbc):
            with open(os.path.join(folder, "penyusun-masuk.txt"),
                      "w", encoding="utf-8") as f:
                f.write("%s\n%s\n%s\n" % (
                    sumber, keluar_nbc,
                    os.path.dirname(sumber)))
            hasil = jalankan([vm, penyusun_nbc], env, cwd=folder)
            print(hasil.strip().splitlines()[0])

        program_nbc = os.path.join(AKAR, "dist",
                                   "uji-pemutar.nbc")
        kompilasi_nusantara(
            os.path.join(AKAR, "uji-pemutar.nus"), program_nbc)
        pengemas_nbc = os.path.join(folder, "pengemas.nbc")
        kompilasi_nusantara(
            os.path.join(AKAR, "pengemas", "pengemas.nus"),
            pengemas_nbc)

        baris_masuk = ["-", "-", "-", program_nbc,
                       os.path.join(AKAR, "uji-pemutar.nus"),
                       dex, "id.pla.ujipemutar",
                       "PlaUjiPemutar",
                       str(versi_code), versi_nama,
                       kunci_pem, sertifikat_pem, keluar]
        with open(os.path.join(folder, "pengemas-masuk.txt"),
                  "w", encoding="utf-8") as f:
            f.write("\n".join(baris_masuk) + "\n")
        hasil = jalankan([vm, pengemas_nbc], env, cwd=folder)
        print(hasil.strip().splitlines()[0])
    print("APK uji selesai: %s" % keluar)
    return 0


if __name__ == "__main__":
    sys.exit(main())
