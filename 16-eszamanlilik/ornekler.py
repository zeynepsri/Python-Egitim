"""🍽️ Dünya 16: Yoğun Lokanta (Eşzamanlılık)"""
import asyncio
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def indir(dosya_no):
    """Bekleme işi: yemeğin pişmesini beklemek gibi (time.sleep)."""
    time.sleep(0.5)
    return f"dosya_{dosya_no}.txt"


def asal_say(aralik):
    """Hesap işi: soğan doğramak gibi. Aralıktaki asalları sayar."""
    baslangic, bitis = aralik
    adet = 0
    for n in range(max(2, baslangic), bitis):
        if all(n % i for i in range(2, int(n ** 0.5) + 1)):
            adet += 1
    return adet


def sure_olc(etiket, fonk):
    t0 = time.perf_counter()
    sonuc = fonk()
    print(f"{etiket:<32} {time.perf_counter() - t0:5.2f} sn")
    return sonuc


def lock_ornegi():
    sayac = 0
    kilit = threading.Lock()

    def arttir():
        nonlocal sayac
        for _ in range(100_000):
            with kilit:
                sayac += 1

    threadler = [threading.Thread(target=arttir) for _ in range(5)]
    for t in threadler:
        t.start()
    for t in threadler:
        t.join()
    print("Kasa (beklenen 500000):", sayac)


async def veri_getir(i, semafor):
    async with semafor:  # Aynı anda en fazla 3 iş
        print(f"  📝 Masa {i} sipariş verdi")
        await asyncio.sleep(0.5)
        print(f"  🍲 Masa {i} servis edildi")
        return i * 10


async def async_main():
    semafor = asyncio.Semaphore(3)
    sonuclar = await asyncio.gather(*(veri_getir(i, semafor) for i in range(6)))
    return sonuclar


def main():
    dosyalar = range(6)

    print("🍽️ HÜSNÜ USTA'NIN LOKANTASI\n")
    print("=== ⏳ Bekleme işi: 6 masa ===")
    sure_olc("Tek garson (sıralı)", lambda: [indir(d) for d in dosyalar])
    sure_olc("Garson ajansı (6 thread)",
             lambda: list(ThreadPoolExecutor(max_workers=6).map(indir, dosyalar)))

    print("\n=== 🔥 Hesap işi: asal sayma ===")
    araliklar = [(i, i + 50_000) for i in range(0, 200_000, 50_000)]
    s1 = sure_olc("Sıralı", lambda: sum(asal_say(a) for a in araliklar))
    with ThreadPoolExecutor() as havuz:
        sure_olc("ThreadPool (GIL yüzünden yavaş)", lambda: sum(havuz.map(asal_say, araliklar)))
    with ProcessPoolExecutor() as havuz:
        s2 = sure_olc("ProcessPool (paralel)", lambda: sum(havuz.map(asal_say, araliklar)))
    print("Sonuçlar aynı mı?", s1 == s2, f"({s1} asal)")

    print("\n=== 🔒 Kasa kilidi (Lock) ===")
    lock_ornegi()

    print("\n=== ⚡ Süper garson: asyncio + Semaphore (mutfak aynı anda en fazla 3) ===")
    t0 = time.perf_counter()
    sonuc = asyncio.run(async_main())
    print("Servis edilen masalar:", sonuc, f"| Süre: {time.perf_counter() - t0:.2f} sn (6 x 0.5 sn iş)")


# multiprocessing kullanan kod bu blok içinde olmalı!
if __name__ == "__main__":
    main()
