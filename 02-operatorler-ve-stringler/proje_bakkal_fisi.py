"""
🛠️ Dünya 02 Projesi: Bakkal Fiş Yazıcı

Hasan Amca siparişi tek satırda söylüyor:
    2 simit, 3 çay, 1 ayran

Pito:
  1) Siparişi virgüllerden parçalar
  2) Her parçadan adeti ve ürünü ayırır
  3) Toplamı hesaplar
  4) Müşterinin verdiği paradan para üstünü BANKNOT BANKNOT hesaplar (// ve %)
  5) Şık bir fiş basar

Not: Bu dünyada henüz döngü ve "if" öğrenmedik ama projede biraz kullandık.
Sonraki iki dünyada tam olarak ne işe yaradıklarını göreceksin. Şimdilik
"her ürün için tekrarla" ve "eğer" diye oku.

Bu dünyada öğrendiklerin: split, strip, lower, title, //, %, f-string hizalama
"""

# Fiyat listesi (Dünya 06'da "sözlük" diye detaylı öğreneceğiz)
FIYATLAR = {"simit": 10, "çay": 15, "ayran": 20, "poğaça": 18, "su": 8, "gazete": 25}

print("🏪 HASAN AMCA'NIN BAKKALI")
print("Ürünler:", ", ".join(f"{urun} ({fiyat} TL)" for urun, fiyat in FIYATLAR.items()))
siparis = input("\nSipariş (örn: 2 simit, 3 çay): ")

print("\n" + "=" * 34)
print(f"{'HASAN AMCA BAKKALI':^34}")
print(f"{'Kuruluş 1987 · Eksik olmayın':^34}")
print("=" * 34)

toplam = 0
for parca in siparis.split(","):          # "2 simit" , " 3 çay" ...
    parca = parca.strip().lower()         # "2 simit"
    adet_metni, urun = parca.split(" ", 1)  # "2" ve "simit"
    adet = int(adet_metni)
    birim = FIYATLAR.get(urun, 0)
    if birim == 0:
        print(f"⚠️  '{urun}' bizde yok, atladım.")
        continue
    tutar = adet * birim
    toplam += tutar
    satir = f"{adet} x {urun.title()}"
    print(f"{satir:<20}{tutar:>10} TL")

print("-" * 34)
print(f"{'TOPLAM':<20}{toplam:>10} TL")

odenen = int(input("\nMüşteri kaç TL verdi? "))
para_ustu = odenen - toplam

if para_ustu < 0:
    print(f"😬 {-para_ustu} TL eksik! Hasan Amca: 'Sonra getirirsin evladım.'")
else:
    print(f"\n💵 Para üstü: {para_ustu} TL")
    # Banknot banknot ayırma: // ile kaç tane, % ile kalanı bul
    kalan = para_ustu
    for banknot in [200, 100, 50, 20, 10, 5, 1]:
        adet = kalan // banknot
        kalan = kalan % banknot
        if adet > 0:
            print(f"   {adet} x {banknot} TL")

print("=" * 34)
print(f"{'Yine bekleriz! 🙏':^34}")
