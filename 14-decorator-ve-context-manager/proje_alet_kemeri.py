"""
🛠️ Dünya 14 Projesi: Pito'nun Alet Kemeri 🧰🎁

Gerçek projelerde kullanılabilecek yardımcı decorator'lar ve context manager:

    @zamanla              -> fonksiyonun çalışma süresini yazdırır
    @onbellek(sure=60)    -> sonuçları belirli süre önbellekte tutar (TTL cache)
    @tekrar_dene(...)     -> hata durumunda belirli sayıda tekrar dener (artan bekleme ile)
    @hiz_siniri(...)      -> fonksiyonun saniyede en fazla N kez çağrılmasını sağlar
    Zamanlayici           -> with bloğunun süresini ölçer

Bu dosyayı modül olarak import edebilirsin:
    from proje_alet_kemeri import zamanla, onbellek

Bu dünyada öğrendiklerin: closure, decorator, parametreli decorator,
functools.wraps, context manager, *args/**kwargs
"""
import functools
import random
import time


def zamanla(fonk):
    @functools.wraps(fonk)
    def sarmalayici(*args, **kwargs):
        baslangic = time.perf_counter()
        try:
            return fonk(*args, **kwargs)
        finally:
            sure = (time.perf_counter() - baslangic) * 1000
            print(f"⏱  {fonk.__name__} {sure:.2f} ms sürdü")
    return sarmalayici


def onbellek(sure=60):
    """Sonuçları `sure` saniye boyunca saklar (Time-To-Live cache)."""
    def decorator(fonk):
        depo = {}

        @functools.wraps(fonk)
        def sarmalayici(*args, **kwargs):
            anahtar = (args, tuple(sorted(kwargs.items())))
            simdi = time.monotonic()
            if anahtar in depo:
                deger, zaman = depo[anahtar]
                if simdi - zaman < sure:
                    print(f"💾 önbellekten: {fonk.__name__}{args}")
                    return deger
            deger = fonk(*args, **kwargs)
            depo[anahtar] = (deger, simdi)
            return deger

        sarmalayici.temizle = depo.clear
        return sarmalayici
    return decorator


def tekrar_dene(deneme=3, bekleme=0.1, hatalar=(Exception,)):
    """Belirtilen hatalarda tekrar dener; her denemede bekleme süresi ikiye katlanır."""
    def decorator(fonk):
        @functools.wraps(fonk)
        def sarmalayici(*args, **kwargs):
            gecikme = bekleme
            for i in range(1, deneme + 1):
                try:
                    return fonk(*args, **kwargs)
                except hatalar as hata:
                    if i == deneme:
                        print(f"❌ {deneme} denemenin hepsi başarısız oldu")
                        raise
                    print(f"🔁 {i}. deneme başarısız ({hata}), {gecikme:.2f} sn sonra tekrar...")
                    time.sleep(gecikme)
                    gecikme *= 2
        return sarmalayici
    return decorator


def hiz_siniri(saniyede=2):
    """Fonksiyonun saniyede en fazla `saniyede` kez çalışmasını sağlar."""
    aralik = 1.0 / saniyede

    def decorator(fonk):
        son_cagri = [0.0]  # closure içinde değiştirilebilir olması için liste

        @functools.wraps(fonk)
        def sarmalayici(*args, **kwargs):
            gecen = time.monotonic() - son_cagri[0]
            if gecen < aralik:
                time.sleep(aralik - gecen)
            son_cagri[0] = time.monotonic()
            return fonk(*args, **kwargs)
        return sarmalayici
    return decorator


class Zamanlayici:
    def __init__(self, etiket="Blok"):
        self.etiket = etiket
        self.sure = 0.0

    def __enter__(self):
        self._baslangic = time.perf_counter()
        return self

    def __exit__(self, *hata_bilgisi):
        self.sure = time.perf_counter() - self._baslangic
        print(f"⏱  [{self.etiket}] {self.sure:.3f} sn")
        return False


# ------------------- Demo -------------------
@zamanla
@onbellek(sure=5)
def yavas_kare(n):
    time.sleep(0.2)  # Yavaş bir veritabanı/API sorgusunu taklit eder
    return n * n


@tekrar_dene(deneme=4, bekleme=0.05, hatalar=(ConnectionError,))
def guvenilmez_servis():
    if random.random() < 0.6:
        raise ConnectionError("Sunucuya ulaşılamadı")
    return "✅ Veri alındı"


@hiz_siniri(saniyede=5)
def api_cagrisi(i):
    return f"istek {i}"


def main():
    print("--- @onbellek + @zamanla ---")
    yavas_kare(4)
    yavas_kare(4)   # önbellekten, çok hızlı
    yavas_kare(5)

    print("\n--- @tekrar_dene ---")
    random.seed(3)
    try:
        print(guvenilmez_servis())
    except ConnectionError:
        print("Servis kullanılamıyor.")

    print("\n--- @hiz_siniri + Zamanlayici ---")
    with Zamanlayici("5 API çağrısı (saniyede en fazla 5)"):
        for i in range(5):
            api_cagrisi(i)


if __name__ == "__main__":
    main()
