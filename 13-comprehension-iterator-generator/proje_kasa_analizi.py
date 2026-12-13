"""
🛠️ Dünya 13 Projesi: Usta Rıza'nın Kasa Defteri 🥙

Kayıt formatı (her satır bir sipariş):
    2026-12-13 12:05:32 | Kadıköy | Tavuk Dürüm | 2 | 190.00 | TAMAM

Analiz bir GENERATOR HATTI ile yapılır:
    satirlari_oku → ayristir → (filtrele) → istatistik

Dosya 10 GB bile olsa bellekte aynı anda TEK satır tutulur. 🐜

Kullanım:
    python proje_kasa_analizi.py               # örnek kayıt üretir, analiz eder, siler
    python proje_kasa_analizi.py kasa.log      # kendi dosyanı analiz eder

Bu dünyada öğrendiklerin: generator, yield, generator ifadeleri,
comprehension, pipeline, Counter, sys.argv
"""
import random
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

SUBELER = ["Kadıköy", "Beşiktaş", "Bakırköy"]
URUNLER = {
    "Tavuk Dürüm": 95, "Et Dürüm": 130, "İskender": 320, "Porsiyon Döner": 260,
    "Ayran": 40, "Künefe": 150, "Pilav Üstü": 210,
}
POPULERLIK = [30, 18, 10, 12, 35, 8, 10]           # Ayran ve tavuk dürüm çok satar
SAAT_AGIRLIK = [0] * 10 + [3, 8, 25, 22, 8, 5, 6, 10, 18, 20, 12, 6, 3, 1]   # 00-23


# ---------------- Örnek veri üretici (o da bir generator!) ----------------
def ornek_kayitlar(adet, tohum=42):
    rnd = random.Random(tohum)
    baslangic = datetime(2026, 1, 1)
    for _ in range(adet):
        gun = baslangic + timedelta(days=rnd.randint(0, 346))
        saat = rnd.choices(range(24), weights=SAAT_AGIRLIK)[0]
        zaman = gun.replace(hour=saat, minute=rnd.randint(0, 59), second=rnd.randint(0, 59))
        urun = rnd.choices(list(URUNLER), weights=POPULERLIK)[0]
        adet_ = rnd.choices([1, 2, 3, 4], weights=[60, 25, 10, 5])[0]
        durum = "IPTAL" if rnd.random() < 0.04 else "TAMAM"
        yield f"{zaman:%Y-%m-%d %H:%M:%S} | {rnd.choice(SUBELER)} | {urun} | {adet_} | {URUNLER[urun] * adet_:.2f} | {durum}"
        if rnd.random() < 0.002:
            yield "### yazıcı kâğıdı sıkıştı ###"     # Gerçek hayattaki gibi bozuk satırlar


# ---------------- Generator hattı ----------------
def satirlari_oku(dosya):
    with open(dosya, encoding="utf-8") as f:
        for satir in f:
            yield satir.rstrip("\n")


def ayristir(satirlar):
    """Her satırı sözlüğe çevirir, bozuk satırları sessizce atlar."""
    for satir in satirlar:
        parcalar = [p.strip() for p in satir.split("|")]
        if len(parcalar) != 6:
            continue
        zaman, sube, urun, adet, tutar, durum = parcalar
        try:
            yield {
                "zaman": datetime.strptime(zaman, "%Y-%m-%d %H:%M:%S"),
                "sube": sube, "urun": urun, "adet": int(adet),
                "tutar": float(tutar), "durum": durum,
            }
        except ValueError:
            continue


def sadece_tamamlananlar(kayitlar):
    return (k for k in kayitlar if k["durum"] == "TAMAM")


def hat(dosya):
    """Tüm hattı kurar. Hiçbir şey okunmaz, ta ki biri next() diyene kadar!"""
    return ayristir(satirlari_oku(dosya))


# ---------------- Analiz ----------------
def analiz_et(dosya):
    t0 = time.perf_counter()
    urun_adet = Counter()
    sube_ciro = defaultdict(float)
    saatlik = Counter()
    toplam = iptal = 0

    for k in hat(dosya):                          # Tek geçişte her şeyi topla
        toplam += 1
        if k["durum"] == "IPTAL":
            iptal += 1
            continue
        urun_adet[k["urun"]] += k["adet"]
        sube_ciro[k["sube"]] += k["tutar"]
        saatlik[k["zaman"].hour] += 1

    sure = time.perf_counter() - t0
    genel_ciro = sum(sube_ciro.values())

    print(f"\n📒 {Path(dosya).name}: {toplam:,} sipariş, {sure:.2f} sn'de analiz edildi")
    print("═" * 52)

    print("\n🏆 En çok satan 5 ürün:")
    madalyalar = ["🥇", "🥈", "🥉", "  ", "  "]
    for madalya, (urun, adet) in zip(madalyalar, urun_adet.most_common(5)):
        print(f"  {madalya} {urun:<15} {adet:>8,} adet")

    print("\n🏪 Şube ciroları:")
    en_buyuk = max(sube_ciro.values())
    for sube, ciro in sorted(sube_ciro.items(), key=lambda x: -x[1]):
        cubuk = "█" * int(ciro / en_buyuk * 25)
        print(f"  {sube:<9} {cubuk:<25} {ciro:>14,.0f} TL")
    print(f"  {'TOPLAM':<9} {'':<25} {genel_ciro:>14,.0f} TL")

    print("\n⏰ Saatlik yoğunluk:")
    en_yogun = max(saatlik.values())
    for saat in sorted(saatlik):
        print(f"  {saat:02d}:00 {'▇' * int(saatlik[saat] / en_yogun * 30)}")
    pik, _ = saatlik.most_common(1)[0]
    print(f"  🔥 En yoğun saat: {pik:02d}:00. Usta Rıza bu saatte şişi ikiye katlamalı!")

    print(f"\n❌ İptal oranı: %{iptal / toplam * 100:.1f} ({iptal:,} sipariş)")

    # Hattı yeniden kurup sadece 3 büyük siparişi bul (generator tükenir, tekrar kurulur!)
    buyukler = (k for k in sadece_tamamlananlar(hat(dosya)) if k["adet"] >= 4 and k["tutar"] > 1000)
    print("\n🎉 İlk 3 dev sipariş:")
    for _, k in zip(range(3), buyukler):
        print(f"  {k['zaman']:%d.%m %H:%M} {k['sube']:<9} {k['adet']} x {k['urun']} = {k['tutar']:,.0f} TL")


def main():
    if len(sys.argv) > 1:
        dosya = Path(sys.argv[1])
        if not dosya.exists():
            print(f"❌ Dosya bulunamadı: {dosya}")
            return
        analiz_et(dosya)
        return

    dosya = Path(__file__).parent / "ornek_kasa.log"
    print("📝 200.000 satırlık örnek kasa kaydı üretiliyor...")
    with open(dosya, "w", encoding="utf-8") as f:
        for satir in ornek_kayitlar(200_000):      # Üretirken de bellekte tek satır!
            f.write(satir + "\n")
    print(f"   Dosya boyutu: {dosya.stat().st_size / 1_048_576:.1f} MB")
    analiz_et(dosya)
    dosya.unlink()


if __name__ == "__main__":
    main()
