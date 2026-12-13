"""
🛠️ Dünya 16 Projesi: Eşzamanlı İndirici 🍽️

Lokanta benzetmesiyle:
  Sıralı   = tek garson, her masayı bitirmeden diğerine geçmiyor
  Thread   = garson ajansı (5 garson)
  Asyncio  = tek süper garson, beklerken başka masaya bakıyor

20 "dosyayı" üç farklı yöntemle indirir ve süreleri karşılaştırır:
  1) Sıralı
  2) ThreadPoolExecutor
  3) asyncio (Semaphore ile eşzamanlılık sınırı)

Gerçek ağ isteği yerine rastgele gecikme ve %10 hata olasılığı ile simülasyon yapılır;
böylece internet bağlantısı olmadan çalışır. Gerçek indirme için
`sahte_indir` fonksiyonunu requests (thread) veya httpx/aiohttp (async) ile değiştirebilirsin.

Bu dünyada öğrendiklerin: threading, concurrent.futures, asyncio, Lock, dataclass, hata yönetimi
"""
import asyncio
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass

DOSYA_SAYISI = 20
ESZAMANLI = 5


@dataclass
class Sonuc:
    dosya: str
    boyut_kb: int = 0
    hata: str | None = None


class IndirmeHatasi(Exception):
    pass


class IlerlemeCubugu:
    """Thread-safe ilerleme çubuğu."""

    def __init__(self, toplam, etiket):
        self.toplam = toplam
        self.etiket = etiket
        self.biten = 0
        self._kilit = threading.Lock()

    def guncelle(self):
        with self._kilit:
            self.biten += 1
            oran = self.biten / self.toplam
            cubuk = "█" * int(oran * 30) + "░" * (30 - int(oran * 30))
            print(f"\r{self.etiket:<10} [{cubuk}] {self.biten}/{self.toplam}", end="", flush=True)
            if self.biten == self.toplam:
                print()


def _gecikme_ve_boyut(dosya_no):
    rnd = random.Random(dosya_no)  # Her yöntemde aynı dosya aynı davranır
    return rnd.uniform(0.1, 0.4), rnd.randint(100, 5000), rnd.random() < 0.1


# ---------- 1 ve 2: Senkron (thread'lerle de kullanılır) ----------
def sahte_indir(dosya_no: int) -> Sonuc:
    gecikme, boyut, hata_var = _gecikme_ve_boyut(dosya_no)
    time.sleep(gecikme)
    if hata_var:
        raise IndirmeHatasi("Bağlantı koptu")
    return Sonuc(f"dosya_{dosya_no:02d}.zip", boyut)


def guvenli_indir(dosya_no: int, cubuk: IlerlemeCubugu) -> Sonuc:
    try:
        return sahte_indir(dosya_no)
    except IndirmeHatasi as h:
        return Sonuc(f"dosya_{dosya_no:02d}.zip", hata=str(h))
    finally:
        cubuk.guncelle()


def sirali_indir() -> list[Sonuc]:
    cubuk = IlerlemeCubugu(DOSYA_SAYISI, "Sıralı")
    return [guvenli_indir(i, cubuk) for i in range(DOSYA_SAYISI)]


def thread_ile_indir() -> list[Sonuc]:
    cubuk = IlerlemeCubugu(DOSYA_SAYISI, "Thread")
    sonuclar = []
    with ThreadPoolExecutor(max_workers=ESZAMANLI) as havuz:
        gorevler = [havuz.submit(guvenli_indir, i, cubuk) for i in range(DOSYA_SAYISI)]
        for gorev in as_completed(gorevler):  # Bitme sırasına göre
            sonuclar.append(gorev.result())
    return sorted(sonuclar, key=lambda s: s.dosya)


# ---------- 3: asyncio ----------
async def async_indir(dosya_no: int, semafor: asyncio.Semaphore, cubuk: IlerlemeCubugu) -> Sonuc:
    async with semafor:
        gecikme, boyut, hata_var = _gecikme_ve_boyut(dosya_no)
        await asyncio.sleep(gecikme)
        cubuk.guncelle()
        if hata_var:
            return Sonuc(f"dosya_{dosya_no:02d}.zip", hata="Bağlantı koptu")
        return Sonuc(f"dosya_{dosya_no:02d}.zip", boyut)


async def asyncio_ile_indir() -> list[Sonuc]:
    cubuk = IlerlemeCubugu(DOSYA_SAYISI, "Asyncio")
    semafor = asyncio.Semaphore(ESZAMANLI)
    return await asyncio.gather(*(async_indir(i, semafor, cubuk) for i in range(DOSYA_SAYISI)))


# ---------- Rapor ----------
def rapor(sonuclar: list[Sonuc]):
    basarili = [s for s in sonuclar if not s.hata]
    hatali = [s for s in sonuclar if s.hata]
    toplam_mb = sum(s.boyut_kb for s in basarili) / 1024
    print(f"  ✅ {len(basarili)} başarılı ({toplam_mb:.1f} MB)  ❌ {len(hatali)} hatalı: "
          + ", ".join(s.dosya for s in hatali))


def main():
    sureler = {}
    for ad, calistir in [
        ("Sıralı", sirali_indir),
        ("Thread", thread_ile_indir),
        ("Asyncio", lambda: asyncio.run(asyncio_ile_indir())),
    ]:
        t0 = time.perf_counter()
        sonuclar = calistir()
        sureler[ad] = time.perf_counter() - t0
        rapor(sonuclar)

    print("\n📊 Süre karşılaştırması")
    en_yavas = max(sureler.values())
    for ad, sure in sureler.items():
        print(f"  {ad:<8} {sure:5.2f} sn  {'▇' * int(sure / en_yavas * 30)}  (x{en_yavas / sure:.1f})")


if __name__ == "__main__":
    main()
