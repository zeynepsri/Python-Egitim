"""
🛠️ Dünya 12 Projesi: Pito Rent a Car 🚙

Çalıştır:  python main.py
Veriler 'filo.json' dosyasında saklanır (ilk açılışta örnek filo oluşur).

Bu dünyada öğrendiklerin:
  - Kalıtım: Otomobil, Motosiklet, Karavan → Arac
  - Polimorfizm: her araç gunluk_ucret / depozito / kira_hesapla'yı farklı yapar
  - Soyut sınıf: Arac doğrudan üretilemez
  - property: km geri sarılamaz, musait_mi hesaplanır
  - Sihirli metotlar: len(filo), plaka in filo, for arac in filo, filo[plaka]
  - dataclass: Musteri
"""
from pathlib import Path

from araclar import Karavan, Motosiklet, Musteri, Otomobil
from filo import Filo, KiralamaHatasi

DOSYA = Path(__file__).parent / "filo.json"

MENU = """
🚙 PİTO RENT A CAR · {adet} araç · Kasa: {kasa:,.0f} TL
 1) Tüm filo        2) Müsait araçlar   3) Fiyat teklifi
 4) Kirala          5) İade al          0) Çıkış"""


def tur_sec():
    secim = input("Tür? (1 Otomobil, 2 Motosiklet, 3 Karavan, Enter = hepsi): ").strip()
    return {"1": Otomobil, "2": Motosiklet, "3": Karavan}.get(secim)


def main():
    filo = Filo(DOSYA)
    while True:
        print(MENU.format(adet=len(filo), kasa=filo.kasa))
        secim = input("> ").strip()
        try:
            if secim == "1":
                for arac in filo:                       # __iter__
                    print(" ", arac)

            elif secim == "2":
                musaitler = filo.musaitler(tur_sec())
                for arac in musaitler:
                    print(" ", arac)
                if not musaitler:
                    print("  😕 Müsait araç yok.")

            elif secim == "3":
                plaka = input("Plaka: ").strip().upper()
                gun = int(input("Kaç gün? "))
                kira, depozito = filo.teklif(plaka, gun)
                arac = filo[plaka]                      # __getitem__
                print(f"\n  {arac.simge} {arac.marka} {arac.model} · {gun} gün")
                print(f"  Kira     : {kira:>10,.2f} TL" + ("  (haftalık %15 indirim ✨)" if gun >= 7 else ""))
                print(f"  Depozito : {depozito:>10,.2f} TL (iadede geri ödenir)")
                print(f"  Ehliyet  : {arac.gerekli_ehliyet}")

            elif secim == "4":
                plaka = input("Plaka: ").strip().upper()
                if plaka not in filo:                   # __contains__
                    print("  ❌ Böyle bir plaka yok.")
                    continue
                ad = input("Müşteri adı: ").strip()
                ehliyetler = {e.strip().upper() for e in input("Ehliyet sınıfları (örn B,A2): ").split(",") if e.strip()}
                gun = int(input("Kaç gün? "))
                tutar = filo.kirala(plaka, Musteri(ad, ehliyetler), gun)
                print(f"  🔑 Anahtarlar teslim edildi! Tahsil edilen: {tutar:,.2f} TL. İyi yolculuklar {ad}!")

            elif secim == "5":
                plaka = input("Plaka: ").strip().upper()
                km = int(input("Güncel kilometre: "))
                yapilan = filo.iade_al(plaka, km)
                print(f"  ✅ İade alındı. Bu kiralamada {yapilan:,} km yapılmış.")

            elif secim == "0":
                print("🚙 Pito Rent a Car: 'Yolunuz açık olsun!' 👋")
                break

        except KiralamaHatasi as hata:
            print(f"  ⚠️ {hata}")
        except ValueError as hata:
            print(f"  ⚠️ {hata}" if str(hata).startswith(("🚨", "🚐")) else "  ⚠️ Lütfen geçerli bir sayı girin.")


if __name__ == "__main__":
    main()
