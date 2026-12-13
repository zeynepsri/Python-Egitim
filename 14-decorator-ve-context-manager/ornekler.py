"""🎁 Dünya 14: Hediye Paketi (Decorator ve Context Manager)"""
import functools
import os
import shutil
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

print("🎁 LEYLA HANIM'IN HEDİYELİK EŞYA DÜKKÂNI\n")


# ===================== Fonksiyonlar da eşyadır =====================
def bagir(metin):
    return metin.upper() + "!"


def uygula(islem, deger):
    return islem(deger)


f = bagir
print("Fonksiyonu koliye koydum:", f("merhaba"))
print("Fonksiyonu parametre verdim:", uygula(bagir, "selam"))


# ===================== Closure =====================
def indirim_makinesi(oran):
    def uygula(fiyat):
        return round(fiyat * (1 - oran), 2)
    return uygula


kasim = indirim_makinesi(0.20)
yilbasi = indirim_makinesi(0.35)
print(f"\n🏷️ 100 TL → Kasım: {kasim(100)} | Yılbaşı: {yilbasi(100)}")


# ===================== İlk decorator (elle) =====================
def kurdele_tak(hediye):
    def paketli_hediye():
        print("  🎀 Kurdele açılıyor...")
        hediye()
        print("  💌 Kart: Mutlu yıllar!")
    return paketli_hediye


def kupa():
    print("  ☕ Bir kupa!")


print("\n📦 Elle paketleme:")
kupa = kurdele_tak(kupa)
kupa()


# ===================== @ ile ve wraps ile =====================
def zamanla(fonk):
    @functools.wraps(fonk)
    def sarmalayici(*args, **kwargs):
        t0 = time.perf_counter()
        sonuc = fonk(*args, **kwargs)
        print(f"  ⏱️ {fonk.__name__}{args}: {(time.perf_counter() - t0) * 1000:.0f} ms")
        return sonuc
    return sarmalayici


@zamanla
def stok_say(urun):
    """Depodaki ürünü sayar."""
    time.sleep(0.2)
    return 42


print("\n@zamanla:")
adet = stok_say("kupa")
print(f"  Sonuç: {adet} | Adı korundu mu? {stok_say.__name__} | Belgesi: {stok_say.__doc__}")


# ===================== Sayaç decorator =====================
def sayac(fonk):
    @functools.wraps(fonk)
    def sarmalayici(*args, **kwargs):
        sarmalayici.cagri_sayisi += 1
        return fonk(*args, **kwargs)
    sarmalayici.cagri_sayisi = 0
    return sarmalayici


@sayac
def kapi_zili():
    return "🔔"


for _ in range(4):
    kapi_zili()
print(f"\n🔔 Kapı zili {kapi_zili.cagri_sayisi} kez çaldı")


# ===================== Parametreli decorator =====================
def aralikta_olmali(minimum, maksimum):
    def decorator(fonk):
        @functools.wraps(fonk)
        def sarmalayici(*args):
            for a in args:
                if not minimum <= a <= maksimum:
                    raise ValueError(f"{a}, {minimum}-{maksimum} aralığında değil")
            return fonk(*args)
        return sarmalayici
    return decorator


@aralikta_olmali(1, 100)
def indirimli_fiyat(*yuzdeler):
    return f"%{sum(yuzdeler)} indirim"


print("\n🎚️ Parametreli:", indirimli_fiyat(10, 15))
try:
    indirimli_fiyat(10, 150)
except ValueError as h:
    print("   Hata:", h)


# ===================== lru_cache =====================
def fib_yavas(n):
    return n if n < 2 else fib_yavas(n - 1) + fib_yavas(n - 2)


@functools.lru_cache(maxsize=None)
def fib_hizli(n):
    return n if n < 2 else fib_hizli(n - 1) + fib_hizli(n - 2)


t0 = time.perf_counter()
fib_yavas(27)
yavas = time.perf_counter() - t0
t0 = time.perf_counter()
fib_hizli(27)
hizli = time.perf_counter() - t0
print(f"\n⚡ fib(27): önbelleksiz {yavas * 1000:.0f} ms 🐢 | lru_cache {hizli * 1000:.3f} ms 🚀")
print(f"   fib(100) = {fib_hizli(100)} (anında!)")


# ===================== Context manager: sınıf =====================
class Kronometre:
    def __init__(self, etiket):
        self.etiket = etiket

    def __enter__(self):
        print(f"  🔑 Check-in: {self.etiket}")
        self.t0 = time.perf_counter()
        return self

    def __exit__(self, hata_turu, hata, iz):
        self.sure = time.perf_counter() - self.t0
        durum = f"(⚠️ {hata_turu.__name__} oldu ama check-out yine yapıldı)" if hata_turu else ""
        print(f"  🧹 Check-out: {self.sure * 1000:.0f} ms {durum}")
        return False


print("\n🏨 Otel odası:")
with Kronometre("Hediye paketleme"):
    time.sleep(0.1)

try:
    with Kronometre("Riskli iş"):
        1 / 0
except ZeroDivisionError:
    print("  Hata dışarıda yakalandı.")


# ===================== Context manager: contextlib =====================
@contextmanager
def vitrin_acik():
    print("  💡 Vitrin ışıkları açıldı")
    try:
        yield
    finally:
        print("  🌙 Vitrin ışıkları kapandı")


@contextmanager
def gecici_klasor():
    klasor = Path(tempfile.mkdtemp())
    eski = Path.cwd()
    os.chdir(klasor)
    try:
        yield klasor
    finally:
        os.chdir(eski)
        shutil.rmtree(klasor)


print("\n🛍️ contextlib:")
with vitrin_acik():
    print("  Müşteri ağırlanıyor...")

with gecici_klasor() as tmp:
    Path("fatura.txt").write_text("1 kupa: 250 TL", encoding="utf-8")
    print(f"  📁 Geçici klasördeyiz: {os.listdir()}")
print(f"  📁 Klasör silindi mi? {not tmp.exists()}")
