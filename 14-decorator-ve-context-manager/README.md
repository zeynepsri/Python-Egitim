# 🎁 Dünya 14: Hediye Paketi
### Decorator ve Context Manager

> 🧠 **Akılda Kalsın:** Decorator = **hediye paketi.** İçindeki hediyeyi değiştirmeden etrafına bir şey sararsın: kurdele, kart, süs. Context manager = **otel odası.** Girişte anahtarı alırsın, çıkışta oda kendiliğinden toplanır.

---

## 🎬 Sahne

Yılbaşı yaklaşıyor. Pito, Nişantaşı'ndaki bir hediyelik eşya dükkânında yarı zamanlı çalışıyor.

> 🤖 **Pito:** Müşteri bir kupa aldı, "paketler misiniz?" dedi. Kupanın üstüne kurdeleyi yapıştırayım mı? 🤔
>
> 🎀 **Dükkân sahibi Leyla Hanım:** Sakın! Kupaya dokunma. Kupa **olduğu gibi** kalır. Biz onu bir **kutuya koyup** etrafını sararız. Kutuyu açan yine aynı kupayı bulur, ama hediye artık daha özel.

Pito'nun aklına hemen kendi kodu geldi: 20 fonksiyonu var ve her birinin **ne kadar sürdüğünü** ölçmek istiyor. 20 fonksiyonun içine tek tek zaman ölçme kodu yazmak... Fonksiyonlara dokunmadan **paketleyebilse?**

---

## 🧩 Önce Bir Sır: Fonksiyonlar da Birer Eşyadır

Python'da fonksiyonlar, sayılar ve metinler gibi **elden ele verilebilir:**

```python
def bagir(metin):
    return metin.upper() + "!"

f = bagir                 # Fonksiyonu bir koliye koy (çağırmadan! parantez yok)
f("merhaba")              # "MERHABA!"

def uygula(islem, deger):  # Fonksiyonu parametre olarak al
    return islem(deger)

uygula(bagir, "selam")    # "SELAM!"
```

### Closure: Kutunun İçinde Hatırlanan Şey

Bir fonksiyon, **başka bir fonksiyon üretebilir.** Üretilen fonksiyon, doğduğu yeri **hatırlar:**

```python
def indirim_makinesi(oran):
    def uygula(fiyat):
        return fiyat * (1 - oran)        # 'oran'ı hatırlıyor!
    return uygula                        # Fonksiyonu teslim et

kasim_indirimi = indirim_makinesi(0.20)
yilbasi_indirimi = indirim_makinesi(0.35)

kasim_indirimi(100)     # 80.0
yilbasi_indirimi(100)   # 65.0
```

---

## 🎁 Decorator: Fonksiyonu Paketlemek

Artık hazırız. Decorator, **bir fonksiyon alıp etrafı sarılmış yeni bir fonksiyon döndüren** fonksiyondur:

```python
def kurdele_tak(hediye):                   # Paketleme makinesi
    def paketli_hediye():
        print("🎀 Kurdele açılıyor...")
        hediye()                            # Asıl hediye (hiç dokunulmadı!)
        print("💌 Kart: Mutlu yıllar!")
    return paketli_hediye

def kupa():
    print("☕ Bir kupa!")

kupa = kurdele_tak(kupa)                   # Kupayı paketle
kupa()
# 🎀 Kurdele açılıyor...
# ☕ Bir kupa!
# 💌 Kart: Mutlu yıllar!
```

```
     ┌─────────────── paketli_hediye ───────────────┐
     │  🎀 önce                                      │
     │     ┌──────────── kupa ────────────┐         │
     │     │       ☕ asıl iş              │         │
     │     └──────────────────────────────┘         │
     │  💌 sonra                                     │
     └───────────────────────────────────────────────┘
```

### ✨ `@` Kısayolu

`kupa = kurdele_tak(kupa)` yazmak yerine:

```python
@kurdele_tak
def kupa():
    print("☕ Bir kupa!")
```

Tamamen aynı şey! `@` = **"Bu fonksiyonu tanımladıktan hemen sonra şununla paketle."**

### Gerçek Bir Paket: Her Hediyeye Uyan Kutu

Paketlediğimiz fonksiyon parametre alıyorsa ve bir şey döndürüyorsa, paket bunları **olduğu gibi aktarmalı:**

```python
import functools
import time

def zamanla(fonk):
    @functools.wraps(fonk)                  # Hediyenin etiketini (adını) koru
    def sarmalayici(*args, **kwargs):       # Ne gelirse kabul et
        baslangic = time.perf_counter()
        sonuc = fonk(*args, **kwargs)       # Ne gelirse olduğu gibi ilet
        print(f"⏱️ {fonk.__name__}: {time.perf_counter() - baslangic:.3f} sn")
        return sonuc                        # Sonucu olduğu gibi teslim et
    return sarmalayici

@zamanla
def stok_say(urun):
    time.sleep(0.5)
    return 42

adet = stok_say("kupa")     # ⏱️ stok_say: 0.501 sn
```

> 🪤 **Pito'nun Tuzağı:** `@functools.wraps(fonk)` yazmazsan paketlenen fonksiyonun adı `sarmalayici` olur! Hata mesajlarında, belgelerde her şey karışır. Hediyenin üstündeki isim etiketini paketin dışına da yapıştır.

> 🪤 **Pito'nun Tuzağı 2:** İçerideki `return sonuc`'u unutursan, paketlenmiş fonksiyon her zaman `None` döndürür. Kutuyu açtın, içi boş! 📦💨

### Ayarlanabilir Paket: Parametre Alan Decorator

"Kaç kat kâğıtla sarayım?" gibi ayar istiyorsan bir kat daha kutu:

```python
def tekrar_dene(kac_kez=3):                 # 1. Ayarı al
    def decorator(fonk):                    # 2. Fonksiyonu al
        @functools.wraps(fonk)
        def sarmalayici(*args, **kwargs):   # 3. Çağrıyı al
            for deneme in range(1, kac_kez + 1):
                try:
                    return fonk(*args, **kwargs)
                except ConnectionError:
                    print(f"🔁 {deneme}. deneme başarısız")
            raise ConnectionError("Hepsi başarısız")
        return sarmalayici
    return decorator

@tekrar_dene(kac_kez=5)
def kargo_firmasina_baglan():
    ...
```

### Aslında Hep Kullanıyordun!

```python
@property           # Dünya 12
@classmethod        # Dünya 12
@dataclass          # Dünya 12
@functools.lru_cache    # Sonuçları hatırla (önbellek)
@app.route("/")     # Flask web sitesi
@app.get("/urunler")    # FastAPI
@pytest.fixture     # Dünya 15
```

### ⚡ Bedava Süper Güç: `lru_cache`

```python
@functools.lru_cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

fib(100)    # Anında! (Önbelleksiz yıllar sürerdi 🐢)
```

---

## 🏨 Context Manager: Otel Odası

`with`'i [Dünya 09](../09-dosya-islemleri/)'da gördün: `with open(...) as f:` dosyayı otomatik kapatıyordu. Bu bir **context manager**'dır.

Otel düşün:
- **Check-in** (`__enter__`): Anahtarı alırsın, oda hazırlanır.
- **Konaklama** (`with` bloğu): İstediğini yaparsın.
- **Check-out** (`__exit__`): Oda temizlenir. **Kavga etsen de, yangın alarmı çalsa da** (hata olsa da) check-out olur.

### Kendi Otelini Aç: Sınıf ile

```python
class Kronometre:
    def __enter__(self):                         # Check-in
        self.baslangic = time.perf_counter()
        return self                              # 'as' ile verilecek anahtar

    def __exit__(self, hata_turu, hata, iz):     # Check-out (HER DURUMDA)
        self.sure = time.perf_counter() - self.baslangic
        print(f"⏱️ {self.sure:.2f} sn sürdü")
        return False                             # Hata varsa gizleme, yukarı ilet

with Kronometre() as k:
    hediyeleri_paketle()
```

### Kısa Yol: `@contextmanager`

```python
from contextlib import contextmanager

@contextmanager
def vitrin_acik():
    print("💡 Vitrin ışıkları açıldı")      # Check-in
    try:
        yield                                # ← with bloğu burada çalışır
    finally:
        print("🌙 Vitrin ışıkları kapandı") # Check-out (garanti)

with vitrin_acik():
    print("🛍️ Müşteri ağırlanıyor...")
```

[Dünya 13](../13-comprehension-iterator-generator/)'teki `yield` burada da sahnede: "Burada dur, with bloğu çalışsın, sonra devam et."

> 🤖 **Pito diyor ki:** Bir şeyi **açıyorsan kapatman**, **alıyorsan geri vermen**, **kilitliyorsan açman** gerekiyorsa → context manager kullan. Dosyalar, veritabanı bağlantıları, kilitler, geçici klasörler...

---

## 🎒 Çantana Koy

```python
import functools

def decorator(fonk):
    @functools.wraps(fonk)
    def sarmalayici(*args, **kwargs):
        # önce
        sonuc = fonk(*args, **kwargs)
        # sonra
        return sonuc                  # UNUTMA!
    return sarmalayici

def ayarli(x):                         # parametreli decorator = 3 kat
    def decorator(fonk): ...
    return decorator

@functools.lru_cache                   # bedava önbellek

class CM:
    def __enter__(self): ... return self
    def __exit__(self, tur, hata, iz): ... return False

@contextmanager
def cm():
    # giriş
    try: yield deger
    finally: # çıkış (garanti)
```

## 🏋️ Sıra Sende

1. ⭐ `@bagir` decorator'ı: fonksiyonun döndürdüğü metni BÜYÜK HARF yapsın.
2. ⭐⭐ `@sayac`: fonksiyonun kaç kez çağrıldığını saysın (`fonk.cagri_sayisi` ile erişilsin).
3. ⭐⭐ `@pozitif_olmali`: tüm argümanlar pozitif sayı değilse `ValueError` fırlatsın.
4. ⭐⭐ `@lru_cache` ile ve onsuz `fib(32)`'yi zamanla. Fark ne kadar?
5. ⭐⭐⭐ `@yetki_gerekli("admin")` decorator'ı: global bir `aktif_kullanici` sözlüğünün rolü uymuyorsa `PermissionError` fırlatsın.
6. ⭐⭐⭐ `klasore_gec(yol)` context manager'ı: girişte çalışma klasörünü değiştirsin, çıkışta (hata olsa da) eski klasöre dönsün.

## 🛠️ Dünyanın Projesi: Pito'nun Alet Kemeri 🧰

[`proje_alet_kemeri.py`](proje_alet_kemeri.py): Gerçek projelerinde **gerçekten kullanabileceğin** paketler:

| Paket | Ne yapar? |
|---|---|
| `@zamanla` | Fonksiyonun süresini ölçer |
| `@onbellek(sure=60)` | Sonucu 60 saniye hatırlar (süreli önbellek) |
| `@tekrar_dene(deneme=3)` | Hata olursa artan beklemeyle tekrar dener |
| `@hiz_siniri(saniyede=2)` | Fonksiyonun saniyede en fazla N kez çağrılmasını sağlar |
| `Zamanlayici` | `with` bloğunun süresini ölçer |

---

**➡️ Sonraki Dünya:** [👨‍🍳 Jüri Masası](../15-type-hints-ve-test/). Kodunu müşteriden önce jüriye tattırıyoruz.
