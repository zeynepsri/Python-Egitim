"""
🛠️ Dünya 01 Projesi: Taşınma Maliyeti Hesaplayıcı

Pito nakliye firması açtı! Müşteriden bilgileri alıp fiyat çıkarıyor.

Fiyat kuralları (Pito Nakliyat tarifesi):
  - Koli başına       : 40 TL
  - Kilometre başına  : 25 TL
  - Asansörsüz her kat: 150 TL (taşıyıcıların sırtı için 😅)
  - KDV               : %20

Bu dünyada öğrendiklerin: değişkenler, input(), int/float dönüşümü,
aritmetik, sabitler, f-string
"""

# --- Pito Nakliyat tarifesi (değişmeyen değerler → BÜYÜK HARF) ---
KOLI_UCRETI = 40
KM_UCRETI = 25
KAT_UCRETI = 150
KDV_ORANI = 0.20

print("🚚 PİTO NAKLİYAT'A HOŞ GELDİNİZ 🚚")
print("Size hemen bir fiyat çıkaralım.\n")

# --- Müşteriden bilgileri al ---
musteri = input("Adınız: ")
koli_sayisi = int(input("Kaç koliniz var? "))
mesafe = float(input("Yeni ev kaç km uzakta? "))
kat = int(input("Yeni ev kaçıncı katta? (asansör yoksa) "))

# --- Hesaplama ---
koli_tutari = koli_sayisi * KOLI_UCRETI
yol_tutari = mesafe * KM_UCRETI
kat_tutari = kat * KAT_UCRETI

ara_toplam = koli_tutari + yol_tutari + kat_tutari
kdv = ara_toplam * KDV_ORANI
genel_toplam = ara_toplam + kdv

# --- Fiş ---
print()
print("=" * 40)
print(f"{'PİTO NAKLİYAT - FİYAT TEKLİFİ':^40}")
print("=" * 40)
print(f"Müşteri: {musteri}")
print("-" * 40)
satir1 = f"{koli_sayisi} koli x {KOLI_UCRETI} TL"
satir2 = f"{mesafe} km x {KM_UCRETI} TL"
satir3 = f"{kat}. kat x {KAT_UCRETI} TL"
print(f"{satir1:<22}{koli_tutari:>15.2f} TL")   # :<22 → 22 karakterlik alana sola yasla
print(f"{satir2:<22}{yol_tutari:>15.2f} TL")    # :>15 → 15 karakterlik alana sağa yasla
print(f"{satir3:<22}{kat_tutari:>15.2f} TL")
print("-" * 40)
print(f"{'Ara toplam':<22}{ara_toplam:>15.2f} TL")
print(f"{'KDV (%20)':<22}{kdv:>15.2f} TL")
print(f"{'GENEL TOPLAM':<22}{genel_toplam:>15.2f} TL")
print("=" * 40)
print(f"Koli başına ortalama maliyet: {genel_toplam / koli_sayisi:.2f} TL")
print("Yeni evinizde mutluluklar! 🏠")
