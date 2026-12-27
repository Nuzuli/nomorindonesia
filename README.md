# nomorindonesia

Rapikan nomor HP Indonesia yang ditulis macam-macam — `0812-3456-7890`,
`+62 812 3456 7890`, `6281234567890` — jadi satu bentuk rapi, lengkap dengan
link WhatsApp `wa.me`. Tanpa dependensi, tanpa internet.

```bash
pip install nomorindonesia
nomorindonesia 0812-3456-7890
# 0812-3456-7890  |  +6281234567890  |  https://wa.me/6281234567890

nomorindonesia --wa "+62 812 3456 7890"     # link wa.me saja
nomorindonesia --samarkan 081234567890     # 0812****7890, aman dibagikan
nomorindonesia --json 081234567890 0857-1111-2222
```

Catatan jujur: alat ini hanya memeriksa *bentuk* nomor (10–13 digit diawali
08). Ia tidak tahu apakah nomornya aktif, siapa pemiliknya, atau operatornya
apa — nomor bisa pindah operator, jadi tebakan operator sengaja tidak dibuat.
