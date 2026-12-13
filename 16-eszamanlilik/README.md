# 🍽️ Dünya 16: Yoğun Lokanta
### Eşzamanlılık: threading, multiprocessing, asyncio

> 🧠 **Akılda Kalsın:** İyi garson, bir masanın çayı demlenirken **boş durmaz,** başka masanın siparişini alır. Bekleme süresini boşa harcamamak = eşzamanlılık.

---

## 🎬 Sahne

Pito, Eminönü'ndeki bir esnaf lokantasında garsonluğa başladı. Öğle saati, 6 masa dolu.

> 🤖 **Pito:** 1. masanın siparişini aldım, mutfağa verdim. Şimdi yemeğin pişmesini bekliyorum... 🧍
>
> *(8 dakika sonra)*
>
> 🤖 **Pito:** Yemek geldi, servis ettim! Şimdi 2. masaya geçiyorum...
>
> 😤 **2-6. masalar:** 40 DAKİKADIR BEKLİYORUZ!
>
> 👨‍🍳 **Lokantacı Hüsnü Usta:** Pito! Yemek pişerken sen **neden duruyorsun?** Mutfak pişiriyor, sen git öbür masaların siparişini al!

Şimdiye kadar yazdığımız bütün programlar Pito'nun ilk günkü gibiydi: **bir iş bitmeden diğerine geçmez.** İnternetten veri beklerken, dosya inerken program **boşta bekler.**

---

## 🧭 Önce İki Tür İşi Ayırt Et

| İş türü | Ne yapar? | Lokantada | Programda |
|---|---|---|---|
| ⏳ **I/O-bound** (bekleme işi) | Zamanının çoğu **beklemekle** geçer | Yemeğin pişmesini beklemek | İnternet, dosya, veritabanı |
| 🔥 **CPU-bound** (hesap işi) | Zamanının çoğu **çalışmakla** geçer | Soğan doğramak | Büyük hesaplar, görüntü işleme |

Bu ayrım **her şeyi belirler.** Çünkü:

- **Bekleme işinde** tek garson bile çok masaya bakabilir. Beklerken başka işe geçer.
- **Hesap işinde** tek aşçı ne kadar hızlı olursa olsun soğanları tek tek doğrar. Hızlanmak için **daha çok aşçı** lazım.

---

## 🔒 Python'un Bir Tuhaflığı: GIL

Python'da (standart CPython) **tek bir mutfak bıçağı** vardır. Adı **GIL** (Global Interpreter Lock). Aynı anda sadece bir thread (garson/aşçı) Python kodu çalıştırabilir.

```
  Bekleme işi (garsonlar):   Bıçağa ihtiyaçları az. Beklerken bıçağı bırakırlar → 👍 hızlanır
  Hesap işi (aşçılar):       Hepsi bıçak bekler, sırayla doğrarlar             → 👎 hızlanmaz
```

O yüzden:

| İş türü | Doğru araç |
|---|---|
| ⏳ Bekleme işi | `threading` ya da `asyncio` |
| 🔥 Hesap işi | `multiprocessing` (her aşçıya **ayrı mutfak**, ayrı bıçak) |

> 🤖 **Pito diyor ki:** Python 3.13 ile "bıçaksız" (free-threaded, GIL'siz) deneysel bir sürüm de çıktı. Ama henüz varsayılan değil, o yüzden bu kuralları bilmek hâlâ çok önemli.

---

## 👥 Yol 1: threading, Birden Fazla Garson

```python
import threading
import time

def masaya_bak(masa_no):
    print(f"📝 Masa {masa_no} sipariş verdi")
    time.sleep(2)                          # Yemek pişiyor (bekleme)
    print(f"🍲 Masa {masa_no} servis edildi")

garsonlar = [threading.Thread(target=masaya_bak, args=(no,)) for no in range(1, 7)]
for g in garsonlar:
    g.start()          # İşe başla
for g in garsonlar:
    g.join()           # Hepsinin bitmesini bekle
# 6 masa × 2 sn = 12 sn değil, ~2 sn! 🚀
```

### ⚠️ Kasaya Aynı Anda İki Garson

```python
kasa = 0
def hesap_al():
    global kasa
    for _ in range(100_000):
        kasa += 1           # Oku → artır → yaz (3 adım!)
```

İki garson aynı anda kasayı açarsa: ikisi de 50 okur, ikisi de 51 yazar. **1 lira kayboldu!** Buna **race condition** (yarış durumu) denir.

Çözüm: **Kasanın anahtarı tek olsun.**

```python
kasa_kilidi = threading.Lock()

with kasa_kilidi:       # Anahtarı al, işini yap, bırak
    kasa += 1
```

### ✨ Daha Kolay Yol: ThreadPoolExecutor

Garsonları tek tek işe almak yerine bir **ajansla** anlaş:

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=6) as ajans:
    sonuclar = list(ajans.map(masaya_bak, range(1, 7)))
```

---

## 🏭 Yol 2: multiprocessing, Ayrı Mutfaklar

Hesap işleri için her aşçıya **ayrı mutfak** (ayrı Python süreci):

```python
from concurrent.futures import ProcessPoolExecutor

with ProcessPoolExecutor() as mutfaklar:     # Bilgisayarındaki çekirdek sayısı kadar
    sonuclar = list(mutfaklar.map(agir_hesap, veri_parcalari))
```

> 🪤 **Pito'nun Tuzağı:** Windows ve Mac'te `ProcessPoolExecutor` kullanan kod **mutlaka** `if __name__ == "__main__":` içinde olmalı. Yoksa her yeni mutfak, dosyayı baştan çalıştırıp yeni mutfaklar açmaya başlar. 🌀 Sonsuz mutfak!

---

## ⚡ Yol 3: asyncio, Tek Süper Garson

`asyncio` tek bir garsonla (tek thread) **yüzlerce masaya** bakar. Sırrı: her beklemede **"bu arada başka ne yapabilirim?"** diye sorar.

```python
import asyncio

async def masaya_bak(masa_no):                  # async def → "bekleyebilen" fonksiyon
    print(f"📝 Masa {masa_no} sipariş verdi")
    await asyncio.sleep(2)                       # "Bekliyorum, bu arada başka işe bak!"
    print(f"🍲 Masa {masa_no} servis edildi")
    return masa_no

async def ogle_servisi():
    sonuclar = await asyncio.gather(*(masaya_bak(no) for no in range(1, 7)))
    print("Hepsi bitti:", sonuclar)

asyncio.run(ogle_servisi())                      # ~2 sn! Tek garsonla!
```

| Kelime | Anlamı |
|---|---|
| `async def` | "Bu fonksiyon beklerken başkasına yol verebilir" (coroutine) |
| `await` | "Burada bekliyorum, sen bu arada başka işe bak" |
| `asyncio.gather` | "Bunların hepsini aynı anda başlat, hepsi bitince haber ver" |
| `asyncio.run` | Lokantayı aç (olay döngüsünü başlat) |
| `asyncio.Semaphore(3)` | "Mutfak aynı anda en fazla 3 sipariş pişirebilir" |

> 🪤 **Pito'nun Tuzağı:** `async` fonksiyon içinde `time.sleep()` kullanırsan süper garson **gerçekten donar kalır**, hiçbir masaya bakamaz! Her zaman `await asyncio.sleep()` kullan. Aynı şekilde `requests` yerine async destekleyen `httpx` / `aiohttp` gibi kütüphaneler kullanılır.

---

## 🤔 Hangisini Seçeyim?

```
                  İş ne tür?
                       │
         ┌─────────────┴──────────────┐
    🔥 Hesap işi                ⏳ Bekleme işi
         │                            │
  multiprocessing          Kütüphanem async destekliyor mu?
  ProcessPoolExecutor          │                 │
                              Evet             Hayır
                               │                 │
                            asyncio       ThreadPoolExecutor
```

---

## 🎒 Çantana Koy

```python
# Garsonlar (bekleme işi)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=5) as havuz:
    sonuclar = list(havuz.map(fonk, liste))
kilit = threading.Lock();   with kilit: ...

# Ayrı mutfaklar (hesap işi) → if __name__ == "__main__": içinde!
from concurrent.futures import ProcessPoolExecutor

# Süper garson
async def f(): await asyncio.sleep(1)
await asyncio.gather(f(), f(), f())
asyncio.run(main())
sem = asyncio.Semaphore(3);   async with sem: ...
```

## 🏋️ Sıra Sende

1. ⭐ 5 "dosya indirme" işini (`time.sleep(1)`) önce sırayla, sonra `ThreadPoolExecutor` ile çalıştır. Süreleri karşılaştır.
2. ⭐⭐ Lock olmadan 10 thread'in ortak bir sayacı 100.000'er kez artırmasını dene (Python sürümüne göre sorunu görmek için `sayac += 1` öncesine küçük bir `time.sleep(0)` eklemen gerekebilir). Sonra Lock ekle.
3. ⭐⭐ `asyncio.Semaphore` ile aynı anda en fazla 3 işin çalıştığı bir program yaz. Çıktıda bunu göster.
4. ⭐⭐⭐ 1–3.000.000 arası asal sayıları **sırayla**, **ThreadPool ile** ve **ProcessPool ile** say. Hangisi hızlandı, hangisi hızlanmadı? Neden?

## 🛠️ Dünyanın Projesi: Eşzamanlı İndirici

[`proje_eszamanli_indirici.py`](proje_eszamanli_indirici.py): 20 dosyayı (simülasyon) üç yolla indiriyor: **tek garson** (sıralı), **garson ajansı** (thread havuzu) ve **süper garson** (asyncio). Canlı ilerleme çubukları, hata yönetimi ve sonunda süre yarışı! 🏁

```
📊 Süre karşılaştırması
  Sıralı    4.83 sn  ▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇▇  (x1.0)
  Thread    1.06 sn  ▇▇▇▇▇▇                          (x4.6)
  Asyncio   1.06 sn  ▇▇▇▇▇▇                          (x4.6)
```

---

**➡️ Sonraki Dünya:** [🔍 Dedektif Pito](../17-regex-logging-argparse/). Pito metinlerde iz sürmeyi öğreniyor.
