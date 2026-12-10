# Ortalamaya ve devamsızlığa göre karar veren ilk program
gecme_notu = 50
takdir_notu = 85
ders_sayisi = 5

toplam_puan = float(input("Toplam puan: "))
devamsizlik_gun = int(input("Devamsızlık (gün): "))

ortalama = toplam_puan / ders_sayisi
print(f"Ortalama: {ortalama:.2f}")

if ortalama < gecme_notu or devamsizlik_gun > 8:
    print("Başarısız")
elif ortalama < takdir_notu:
    print("Geçti")
else:
    print("Takdir")