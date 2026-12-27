from nomorindonesia.cli import normalisasi, uraikan


def test_semua_bentuk_masuk_jadi_sama():
    for teks in ["081234567890", "0812-3456-7890", "0812 3456 7890",
                 "+6281234567890", "+62 812-3456-7890", "6281234567890",
                 "81234567890", "(+62) 812.3456.7890"]:
        assert normalisasi(teks) == "081234567890", teks


def test_hasil_lengkap():
    h = uraikan("+62 812-3456-7890")
    assert h["valid"] is True
    assert h["lokal"] == "0812-3456-7890"
    assert h["internasional"] == "+6281234567890"
    assert h["whatsapp"] == "https://wa.me/6281234567890"
    assert h["samaran"] == "0812****7890"


def test_yang_ditolak():
    for teks in ["", "0812", "0215551234", "080012345678", "+14155552671",
                 "08123456789012345", "bukan nomor"]:
        assert normalisasi(teks) is None, teks
        assert uraikan(teks)["valid"] is False
