"""
🛠️ Dünya 09 Projesi: Pito'nun Gizli Günlüğü 📔🔐

Veriler 'gunluk.json' dosyasında saklanır. Program kapansa da kaybolmaz!

Özellikler:
  - Şifre ile giriş (ilk açılışta şifre belirlenir)
    (Not: Gerçek uygulamalarda şifre düz yazılmaz, "hash"lenir. Basit tuttuk.)
  - Bugünün notunu yaz (ruh hali emojisiyle)
  - Eski günleri listele / oku
  - Kelimeyle ara
  - Ruh hali istatistiği
  - Günlüğü .txt kitapçık olarak dışa aktar

Bu dünyada öğrendiklerin: json.load/dump, pathlib, with, "a"/"w" modları,
JSONDecodeError, FileNotFoundError
"""
import json
from datetime import date
from pathlib import Path

DOSYA = Path(__file__).parent / "gunluk.json"
KITAPCIK = Path(__file__).parent / "gunluk_kitapcik.txt"
RUH_HALLERI = {"1": "😊", "2": "😐", "3": "😢", "4": "😡", "5": "😴", "6": "🤩"}


def yukle():
    """Günlüğü dosyadan okur. Dosya yoksa ya da bozuksa None döndürür."""
    try:
        with open(DOSYA, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except json.JSONDecodeError:
        print("⚠️ Günlük dosyası bozulmuş! Yedekleyip yeni günlük açıyorum.")
        DOSYA.rename(DOSYA.with_suffix(".bozuk.json"))
        return None


def kaydet(gunluk):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(gunluk, f, ensure_ascii=False, indent=2)


def giris_yap():
    gunluk = yukle()
    if gunluk is None:
        print("📔 Yeni bir günlük açıyoruz!")
        sifre = input("Bir şifre belirle: ")
        gunluk = {"sifre": sifre, "kayitlar": []}
        kaydet(gunluk)
        return gunluk

    for hak in range(3, 0, -1):
        if input(f"🔐 Şifre ({hak} hak): ") == gunluk["sifre"]:
            return gunluk
        print("❌ Yanlış!")
    return None


def yaz(gunluk):
    bugun = date.today().isoformat()
    print("Bugün nasılsın?  " + "  ".join(f"{k}){v}" for k, v in RUH_HALLERI.items()))
    ruh_hali = RUH_HALLERI.get(input("> ").strip(), "😐")
    print("Sevgili günlük... (bitirmek için boş satır)")
    satirlar = []
    while True:
        satir = input()
        if not satir:
            break
        satirlar.append(satir)
    gunluk["kayitlar"].append({"tarih": bugun, "ruh_hali": ruh_hali, "not": "\n".join(satirlar)})
    kaydet(gunluk)
    print(f"✅ {bugun} kaydedildi {ruh_hali}")


def listele(kayitlar):
    if not kayitlar:
        print("📭 Kayıt yok.")
    for no, k in enumerate(kayitlar, start=1):
        ozet = k["not"].split("\n")[0][:35]
        print(f"  {no:>2}. {k['tarih']} {k['ruh_hali']}  {ozet}")


def oku(gunluk):
    listele(gunluk["kayitlar"])
    try:
        k = gunluk["kayitlar"][int(input("Kaçıncı gün? ")) - 1]
    except (ValueError, IndexError):
        print("🤔 Öyle bir gün yok.")
        return
    print(f"\n📅 {k['tarih']} {k['ruh_hali']}\n{'─' * 30}\n{k['not']}\n{'─' * 30}")


def ara(gunluk):
    kelime = input("Aranacak kelime: ").lower()
    bulunanlar = [k for k in gunluk["kayitlar"] if kelime in k["not"].lower()]
    print(f"🔍 {len(bulunanlar)} gün bulundu:")
    listele(bulunanlar)


def istatistik(gunluk):
    sayac = {}
    for k in gunluk["kayitlar"]:
        sayac[k["ruh_hali"]] = sayac.get(k["ruh_hali"], 0) + 1
    toplam = len(gunluk["kayitlar"])
    if not toplam:
        print("Henüz veri yok.")
        return
    print(f"\n📊 {toplam} günlük ruh hali:")
    for emoji, adet in sorted(sayac.items(), key=lambda x: x[1], reverse=True):
        print(f"  {emoji} {'█' * (adet * 20 // toplam):<20} {adet} gün")
    en_cok = max(sayac, key=sayac.get)
    print(f"  En çok hissettiğin: {en_cok}")


def disa_aktar(gunluk):
    with open(KITAPCIK, "w", encoding="utf-8") as f:
        f.write("📔 PİTO'NUN GÜNLÜĞÜ\n" + "═" * 30 + "\n\n")
        for k in gunluk["kayitlar"]:
            f.write(f"{k['tarih']} {k['ruh_hali']}\n{k['not']}\n\n")
    print(f"📤 {KITAPCIK.name} oluşturuldu ({KITAPCIK.stat().st_size} bayt)")


def main():
    gunluk = giris_yap()
    if gunluk is None:
        print("🔒 Günlük kilitlendi. Pito sırlarını kimseye vermez!")
        return
    islemler = {"1": yaz, "2": oku, "3": ara, "4": istatistik, "5": disa_aktar}
    while True:
        print(f"\n📔 {len(gunluk['kayitlar'])} sayfa | 1) Yaz 2) Oku 3) Ara 4) İstatistik 5) Dışa aktar 0) Kapat")
        secim = input("> ").strip()
        if secim == "0":
            print("📕 Günlük kapandı. Her şey güvende. 🔐")
            break
        if secim in islemler:
            islemler[secim](gunluk)


if __name__ == "__main__":
    main()
