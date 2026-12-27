"""Rapikan nomor HP Indonesia ke format lokal, internasional, dan WhatsApp.

Tanpa dependensi, tanpa internet. Hanya memeriksa bentuk nomor
(10-13 digit diawali 08), bukan apakah nomornya aktif atau milik siapa.
"""
import argparse
import json
import re
import sys

POLA = re.compile(r"^08[1-9]\d{7,10}$")


def normalisasi(teks):
    """Kembalikan nomor lokal '08...' atau None kalau bentuknya tidak valid."""
    bersih = re.sub(r"[\s\-().]", "", str(teks).strip())
    if bersih.startswith("+62"):
        bersih = "0" + bersih[3:]
    elif bersih.startswith("62") and len(bersih) >= 11:
        bersih = "0" + bersih[2:]
    elif bersih.startswith("8"):
        bersih = "0" + bersih
    return bersih if POLA.match(bersih) else None


def kelompok(nomor):
    """081234567890 -> 0812-3456-7890 (sisa digit menempel di grup akhir)."""
    return "-".join([nomor[:4], nomor[4:8], nomor[8:]])


def samarkan(nomor):
    return nomor[:4] + "****" + nomor[-4:]


def uraikan(teks):
    nomor = normalisasi(teks)
    if nomor is None:
        return {"masukan": teks, "valid": False}
    internasional = "62" + nomor[1:]
    return {
        "masukan": teks,
        "valid": True,
        "lokal": kelompok(nomor),
        "internasional": "+" + internasional,
        "whatsapp": "https://wa.me/" + internasional,
        "samaran": samarkan(nomor),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="nomorindonesia",
        description="Rapikan nomor HP Indonesia: 08..., +62..., dan link wa.me.",
    )
    parser.add_argument("nomor", nargs="+", help="satu atau beberapa nomor HP")
    parser.add_argument("--json", action="store_true", help="keluaran JSON")
    parser.add_argument("--wa", action="store_true", help="tampilkan link wa.me saja")
    parser.add_argument("--samarkan", action="store_true",
                        help="tampilkan versi samaran saja, aman dibagikan")
    args = parser.parse_args(argv)

    hasil = [uraikan(n) for n in args.nomor]
    if args.json:
        print(json.dumps(hasil, ensure_ascii=False, indent=2))
    else:
        for h in hasil:
            if not h["valid"]:
                print(f"{h['masukan']}: TIDAK VALID (harus 10-13 digit diawali 08)")
            elif args.wa:
                print(h["whatsapp"])
            elif args.samarkan:
                print(h["samaran"])
            else:
                print(f"{h['lokal']}  |  {h['internasional']}  |  {h['whatsapp']}")
    return 0 if all(h["valid"] for h in hasil) else 1


if __name__ == "__main__":
    sys.exit(main())
