# 🥙 Dünya 13: Döner Ustası
### Comprehension, Iterator ve Generator

> 🧠 **Akılda Kalsın:** Usta döneri **istendikçe keser,** sabahtan bütün döneri kesip tabağa yığmaz. Generator da değerleri **istendikçe** üretir, hepsini önceden belleğe doldurmaz.

---

## 🎬 Sahne

Pito, Kadıköy'deki meşhur dönerci Usta Rıza'nın yanında çalışmaya başladı. İlk sabah işe erken geldi:

> 🤖 **Pito:** Usta, bugün 500 porsiyon satarız dedin ya. Ben hepsini şimdiden kestim, tabaklara koydum! 😎
>
> 🔪 **Usta Rıza:** ...
>
> 🔪 **Usta Rıza:** Evladım, **tezgâhta yer kalmadı.** Akşama kadar hepsi soğuyacak. Ya 200 kişi gelirse? 300 porsiyon çöpe mi gidecek? 😤
>
> 🔪 **Usta Rıza:** Bak: müşteri gelir, **"bir porsiyon"** der, **o zaman** keserim. Döner şişte bekler, sıcak kalır, tezgâh boş kalır.

Pito o gün programlamanın en zarif fikirlerinden birini öğrendi.

---

## ⚡ Bölüm 1: Comprehension, Tek Cümlede Sipariş

Önce bir ısınma. [Dünya 04](../04-donguler/)'te liste şöyle dolduruyorduk:

```python
fiyatlar = [120, 150, 95, 180]
kdvli = []
for f in fiyatlar:
    kdvli.append(f * 1.2)
```

Dört satır. Usta bunu **tek cümlede** söyler:

```python
kdvli = [f * 1.2 for f in fiyatlar]
```

Okunuşu: **"fiyatlardaki her f için, f × 1.2'yi listeye koy."**

```
  [  f * 1.2      for f in fiyatlar  ]
     ───┬───      ────────┬────────
   ne koyayım?       neyi gezeyim?
```

### Filtreli

```python
ucuzlar = [f for f in fiyatlar if f < 150]
#                              ─────┬─────
#                         sadece bunları al
```

### Dönüştür + Filtrele

```python
etiketler = [f"{f} TL 🔥" for f in fiyatlar if f > 100]
```

### if-else ile (dikkat, yeri değişiyor!)

```python
durum = ["pahalı" if f > 150 else "uygun" for f in fiyatlar]
```

> 🪤 **Pito'nun Tuzağı:** Sadece **filtre** (`if`) varsa **sona** yazılır. **Dönüşüm** (`if-else`) varsa **başa** yazılır. Karıştırırsan `SyntaxError`.

### Sözlük ve Küme Comprehension

```python
menu = ["Tavuk Dürüm", "Et Dürüm", "İskender"]
uzunluklar = {yemek: len(yemek) for yemek in menu}     # {'Tavuk Dürüm': 11, ...}
harfler = {h for h in "döner" }                        # küme
```

> 🤖 **Pito diyor ki:** Comprehension harika ama okunmaz hale gelirse **klasik döngüye dön.** 3 tane iç içe `for` ve 2 `if` olan bir comprehension kimseyi etkilemez, sadece kafa karıştırır. Okunabilirlik her zaman önce gelir.

---

## 🔁 Bölüm 2: Iterator, "Sıradaki Lütfen!"

`for` döngüsü aslında arka planda ne yapıyor? Bir **sıramatik** kullanıyor:

```python
siparisler = ["dürüm", "porsiyon", "iskender"]
sira = iter(siparisler)       # Sıramatiği çalıştır

next(sira)    # 'dürüm'      → 🔔 Sıradaki!
next(sira)    # 'porsiyon'   → 🔔 Sıradaki!
next(sira)    # 'iskender'   → 🔔 Sıradaki!
next(sira)    # ❌ StopIteration → Sırada kimse kalmadı
```

- **Iterable** (gezilebilir): Üzerinde `for` dönebileceğin her şey (liste, metin, sözlük, dosya...)
- **Iterator** (sıramatik): `next()` dedikçe **bir sonrakini** veren şey. Geri gitmez, bir kere tükenir.

`for x in liste:` aslında şudur: *"iter() ile sıramatik al, StopIteration gelene kadar next() de."*

---

## 🥙 Bölüm 3: Generator, İstendikçe Kes

Usta Rıza'nın felsefesi. İki yolu karşılaştıralım:

```python
# ❌ Pito'nun sabahki yöntemi: hepsini önceden kes
def hepsini_kes(n):
    tabaklar = []
    for i in range(1, n + 1):
        tabaklar.append(f"🥙 Porsiyon {i}")
    return tabaklar          # 500 tabak BİRDEN bellekte

# ✅ Usta'nın yöntemi: istendikçe kes
def istendikce_kes(n):
    for i in range(1, n + 1):
        yield f"🥙 Porsiyon {i}"    # Bir tane ver ve BEKLE
```

`return` yerine **`yield`** kullanan fonksiyona **generator** denir.

```python
dukkan = istendikce_kes(500)    # Hiçbir şey kesilmedi! Sadece usta hazır bekliyor.

next(dukkan)    # '🥙 Porsiyon 1'  → kesti, verdi, DURDU
next(dukkan)    # '🥙 Porsiyon 2'  → kaldığı yerden devam, kesti, verdi, DURDU

for porsiyon in dukkan:          # for ile de çalışır
    print(porsiyon)              # Porsiyon 3, 4, 5...
```

### `yield` Nasıl Çalışır?

```
  return  →  "İşte sonuç, ben bittim."           🏁 (fonksiyon ölür)
  yield   →  "İşte bir tane, ben burada bekliyorum." ⏸️ (fonksiyon uyur)
```

Her `next()` geldiğinde generator **uyandığı yerden** devam eder, bir sonraki `yield`'a kadar çalışır, tekrar uyur. Değişkenleri, nerede kaldığı, hepsi hafızasında.

### Neden Bu Kadar Önemli? 💾

```python
import sys
liste = [x for x in range(1_000_000)]     # 1 milyon sayı BİRDEN
gen   = (x for x in range(1_000_000))     # Generator ifadesi: ( ) ile!

sys.getsizeof(liste)   # ~8.000.000 bayt  🐘
sys.getsizeof(gen)     # ~200 bayt        🐜
```

Aynı işi yapıyorlar, ama biri **40.000 kat** daha az yer kaplıyor!

> 🤖 **Pito diyor ki:** `[ ]` köşeli → liste (hepsini kes). `( )` normal parantez → generator (istendikçe kes). Tek karakterlik fark, devasa sonuç.

### Sonsuz Generator 🔄

Liste sonsuz olamaz (bellek biter). Generator olabilir! Döner şişi gibi, istendiği sürece:

```python
def siparis_numarasi():
    no = 1
    while True:            # Sonsuz! Ama sorun değil, sadece istendiğinde çalışır
        yield f"#{no:04d}"
        no += 1

numaratör = siparis_numarasi()
next(numaratör)   # '#0001'
next(numaratör)   # '#0002'
```

### 🏭 Generator Hattı (Pipeline)

Generator'ların süper gücü: **birbirine bağlanabilmeleri.** Döner dükkânındaki üretim bandı gibi:

```python
def siparisleri_oku(dosya):          # 1. Kasadan fişleri al
    for satir in open(dosya):
        yield satir.strip()

def iptalleri_at(fisler):            # 2. İptal olanları ayıkla
    for fis in fisler:
        if "IPTAL" not in fis:
            yield fis

def tutari_al(fisler):               # 3. Tutarı çıkar
    for fis in fisler:
        yield float(fis.split("|")[-1])

toplam = sum(tutari_al(iptalleri_at(siparisleri_oku("kasa.log"))))
```

Dosya **10 GB** olsa bile bellekte aynı anda **tek bir satır** var! 🤯 Her satır banttan geçer: okunur → ayıklanır → tutarı alınır → toplanır → sonraki satır.

### `yield from`

```python
def tum_subeler():
    yield from ["Kadıköy", "Beşiktaş"]   # Başka bir gezilebilirin hepsini sırayla ver
    yield from ["Bakırköy"]
```

---

## 🧰 Generator Dostları

```python
any(f > 200 for f in fiyatlar)       # En az biri 200'den büyük mü?
all(f > 0 for f in fiyatlar)         # Hepsi pozitif mi?
sum(f for f in fiyatlar if f < 150)  # Ucuzların toplamı
max(siparisler, key=len)

from itertools import islice, count, cycle
list(islice(sonsuz_gen, 5))          # Sonsuzdan ilk 5'i al
```

> 🤖 **Pito diyor ki:** `sum(x for x in ...)` yazarken iç parantez gerekmez, `sum((x for x in ...))` yazmana gerek yok.

---

## 🎒 Çantana Koy

```python
[ifade for x in gezilebilir if sart]        # liste comprehension
[a if sart else b for x in gezilebilir]     # if-else BAŞTA
{k: v for k, v in sozluk.items()}           # sözlük
{x for x in liste}                          # küme
(x for x in liste)                          # 🥙 generator ifadesi

it = iter(liste);  next(it)                 # sıramatik

def gen():
    yield deger                             # ver ve bekle ⏸️
    yield from baska_gezilebilir

list(islice(gen(), 5))   any(...)   all(...)   sum(...)
```

## 🏋️ Sıra Sende

1. ⭐ 1-100 arası **3'e ve 5'e** bölünebilen sayıları comprehension ile bul.
2. ⭐ `["elma", "Armut", "KİRAZ"]` listesini comprehension ile hepsini küçük harfe çevir.
3. ⭐⭐ Kelime listesinden `{kelime: uzunluk}` sözlüğü yap, sadece 4 harften uzun olanlar olsun.
4. ⭐⭐ Sonsuz Fibonacci generator'ı yaz. `islice` ile ilk 20'yi al.
5. ⭐⭐ `parcala(liste, n)` generator'ı: listeyi n'li parçalar halinde versin. `[1..10], 3` → `[1,2,3], [4,5,6], [7,8,9], [10]`
6. ⭐⭐⭐ Bir metin dosyasının **boş olmayan** ve `#` ile **başlamayan** satırlarını veren generator yaz. Sonra bunu başka bir generator'a bağlayıp her satırın kelime sayısını ver (pipeline!).

## 🛠️ Dünyanın Projesi: Usta Rıza'nın Kasa Defteri

[`proje_kasa_analizi.py`](proje_kasa_analizi.py): Usta Rıza'nın 3 şubesi bir yılda **yüz binlerce** sipariş kaydı biriktirdi. Pito bunları **generator hattıyla** analiz ediyor: en çok satan ürünler, şube cirolarının karşılaştırması, öğle yoğunluğu saati, iptal oranı. Dosya ne kadar büyük olursa olsun bellekte aynı anda tek satır! 🥙

```bash
python proje_kasa_analizi.py                 # 200.000 satırlık örnek kayıt üretir ve analiz eder
python proje_kasa_analizi.py kendi_kasan.log
```

---

**➡️ Sonraki Dünya:** [🎁 Hediye Paketi](../14-decorator-ve-context-manager/). Fonksiyonları değiştirmeden süslemeyi öğreniyoruz.
