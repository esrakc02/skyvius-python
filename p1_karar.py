
gecme_notu = 50
takdir_notu = 85
ders_sayisi = 5

# Test verileri
ogrenciler = [
    (410, 3),
    (240, 3),
    (440, 10)
]

print("-" * 65)
print(f"{'Toplam Puan':<15} {'Devamsızlık':<15} {'Ortalama':<15} {'Karar'}")
print("-" * 65)

for toplam_puan, devamsizlik_gun in ogrenciler:

    ortalama = toplam_puan / ders_sayisi

    if ortalama < gecme_notu or devamsizlik_gun > 8:
        karar = "Başarısız"
    elif ortalama < takdir_notu:
        karar = "Geçti"
    else:
        karar = "Takdir"

    print(f"{toplam_puan:<15} {devamsizlik_gun:<15} {ortalama:<15.2f} {karar}")

print("-" * 65)
