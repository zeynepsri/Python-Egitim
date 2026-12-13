"""
🛠️ Dünya 07 Projesi: Mutfak Ölçü Çevirici 🍳

Her iş ayrı bir fonksiyon (tarif). main() sadece tarifleri çağırıyor.

1) Bardak / kaşık → gram   (malzemeye göre: 1 su bardağı un ≠ 1 su bardağı şeker!)
2) Tarif ölçekleme         (4 kişilik tarifi 7 kişiye uyarla)
3) Fırın sıcaklığı         (°C ↔ °F)
4) Pişirme zamanlayıcı     (kaç dakika kaldı, ne zaman hazır)

Bu dünyada öğrendiklerin: def, parametre, varsayılan değer, return,
birden fazla değer döndürme, docstring, scope, sözlükte fonksiyon saklama
"""
from datetime import datetime, timedelta

# 1 ölçü kaç gram? (yaklaşık değerler)
GRAM_TABLOSU = {
    "un":      {"su bardağı": 120, "çay bardağı": 60, "yemek kaşığı": 10, "tatlı kaşığı": 5},
    "şeker":   {"su bardağı": 200, "çay bardağı": 100, "yemek kaşığı": 15, "tatlı kaşığı": 7},
    "pirinç":  {"su bardağı": 190, "çay bardağı": 95, "yemek kaşığı": 13, "tatlı kaşığı": 6},
    "süt":     {"su bardağı": 200, "çay bardağı": 100, "yemek kaşığı": 15, "tatlı kaşığı": 5},
    "tereyağı": {"su bardağı": 220, "çay bardağı": 110, "yemek kaşığı": 14, "tatlı kaşığı": 7},
}

ORNEK_TARIF = {   # 4 kişilik mercimek çorbası
    "kırmızı mercimek (su bardağı)": 1.5,
    "soğan (adet)": 1,
    "havuç (adet)": 1,
    "tereyağı (yemek kaşığı)": 2,
    "su (litre)": 2,
    "tuz (tatlı kaşığı)": 1,
}


# ---------------- TARİFLER (fonksiyonlar) ----------------
def grama_cevir(malzeme, olcu, miktar=1):
    """Bardak/kaşık ölçüsünü grama çevirir. Bilinmiyorsa None döndürür."""
    birim_gram = GRAM_TABLOSU.get(malzeme, {}).get(olcu)
    if birim_gram is None:
        return None
    return birim_gram * miktar


def tarifi_olcekle(tarif, eski_kisi, yeni_kisi):
    """Tarifi yeni kişi sayısına göre ölçekler, YENİ bir sözlük döndürür."""
    oran = yeni_kisi / eski_kisi
    yeni_tarif = {}
    for malzeme, miktar in tarif.items():
        yeni_tarif[malzeme] = round(miktar * oran, 1)
    return yeni_tarif


def c_to_f(celsius):
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def zamanlayici(dakika):
    """Pişirme bitiş saatini ve kalan süreyi döndürür (iki değer!)."""
    bitis = datetime.now() + timedelta(minutes=dakika)
    saat, dk = divmod(dakika, 60)       # divmod = (// ve %) birlikte
    return bitis.strftime("%H:%M"), f"{saat} sa {dk} dk" if saat else f"{dk} dk"


def secenek_sor(soru, secenekler):
    """Numaralı seçenek gösterir, seçileni döndürür."""
    for no, secenek in enumerate(secenekler, start=1):
        print(f"   {no}) {secenek}")
    no = int(input(f"{soru}: "))
    return secenekler[no - 1]


# ---------------- MENÜ İŞLEMLERİ ----------------
def islem_gram():
    malzeme = secenek_sor("Malzeme", list(GRAM_TABLOSU))
    olcu = secenek_sor("Ölçü", list(GRAM_TABLOSU[malzeme]))
    miktar = float(input("Kaç tane? (örn 1.5): ").replace(",", "."))
    gram = grama_cevir(malzeme, olcu, miktar)
    print(f"\n⚖️  {miktar:g} {olcu} {malzeme} ≈ {gram:.0f} gram")


def islem_olcekle():
    print("\n📜 Örnek tarif: Mercimek Çorbası (4 kişilik)")
    yeni_kisi = int(input("Kaç kişilik yapacaksın? "))
    yeni = tarifi_olcekle(ORNEK_TARIF, 4, yeni_kisi)
    print(f"\n🍲 {yeni_kisi} kişilik Mercimek Çorbası:")
    for malzeme, miktar in yeni.items():
        print(f"   • {miktar:g} x {malzeme}")


def islem_sicaklik():
    yon = input("Hangi yönde? (1: °C→°F, 2: °F→°C): ").strip()
    deger = float(input("Sıcaklık: "))
    if yon == "1":
        print(f"🌡️  {deger:g}°C = {c_to_f(deger):.0f}°F")
    else:
        print(f"🌡️  {deger:g}°F = {f_to_c(deger):.0f}°C")


def islem_zamanlayici():
    dakika = int(input("Kaç dakika pişecek? "))
    bitis_saati, sure = zamanlayici(dakika)
    print(f"⏲️  {sure} sonra hazır olacak! (Saat: {bitis_saati})")


def main():
    islemler = {               # Fonksiyonlar da sözlükte saklanabilir! 🤯
        "1": ("⚖️  Bardak/kaşık → gram", islem_gram),
        "2": ("👨‍👩‍👧 Tarifi ölçekle", islem_olcekle),
        "3": ("🌡️  Fırın sıcaklığı", islem_sicaklik),
        "4": ("⏲️  Zamanlayıcı", islem_zamanlayici),
    }
    print("🍳 PİTO'NUN MUTFAK ÇEVİRİCİSİ")
    while True:
        print()
        for tus, (ad, _) in islemler.items():
            print(f" {tus}) {ad}")
        print(" 0) 🚪 Çıkış")
        secim = input("> ").strip()
        if secim == "0":
            print("👵 Nermin Teyze: 'Ellerine sağlık evladım!' 👋")
            break
        if secim in islemler:
            _, fonksiyon = islemler[secim]
            fonksiyon()            # Tarifi çağır!
        else:
            print("🤔 Öyle bir tarif yok.")


if __name__ == "__main__":
    main()
