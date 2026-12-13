# 🧰 Dünya 10: Alet Çantası
### Modüller, Paketler, Standart Kütüphane ve pip

> 🧠 **Akılda Kalsın:** **Tekerleği yeniden icat etme, çantadan çıkar.** Birisi o aleti muhtemelen zaten yaptı.

---

## 🎬 Sahne

Pito evde bir raf takacak. Duvara bakıyor:

> 🤖 **Pito:** Önce bir matkap icat etmem lazım. Motor için bakır tel sarayım, sonra...
>
> 👨‍🔧 **Babası Ahmet Bey:** Pito, dolabın üstündeki **alet çantasını** aç. İçinde matkap var. 1987'den beri. 😄
>
> 🤖 **Pito:** ...ah.
>
> 👨‍🔧 **Ahmet Bey:** Çantada olmayan bir şey lazım olursa **hırdavatçıya** gideriz. Orada her şey var.

Python dünyası da tam böyle:

```
  🧰 Kendi aletlerin            →  kendi yazdığın .py dosyaları (modüller)
  🧰 Babanın alet çantası       →  Standart kütüphane (Python ile beraber gelir)
  🏪 Hırdavatçı                 →  PyPI: 500.000+ paket, pip ile alınır
```

---

## 🔧 Çantadan Alet Çıkarmak: `import`

```python
import math                     # Bütün matematik çantasını al
print(math.sqrt(16))            # Çantadan karekök aletini kullan → 4.0
print(math.pi)                  # 3.14159...
```

`math.sqrt` okunuşu: **"math çantasının içindeki sqrt aleti."**

### Farklı Alma Şekilleri

```python
from math import sqrt, pi       # Çantadan sadece bu iki aleti al
print(sqrt(16))                 # Artık "math." yazmana gerek yok

import datetime as dt           # Çantaya kısa bir lakap tak
print(dt.date.today())
```

> 🪤 **Pito'nun Tuzağı:** `from math import *` ("çantadaki HER ŞEYİ masaya dök") yapma. Masada neyin nereden geldiği karışır, iki çantada aynı isimli alet varsa biri diğerinin üstüne yazar.

> 🪤 **Pito'nun Tuzağı 2:** Kendi dosyana `random.py` ya da `math.py` adını verme! Python önce senin dosyanı bulur, gerçek çantayı göremez:
> ```
> AttributeError: module 'random' has no attribute 'randint'
> ```
> Bu hatayı görürsen klasörünü kontrol et. 😉

---

## 🛠️ Kendi Aletini Yapmak

Her `.py` dosyası aslında bir **modüldür** (alet). Bu klasördeki [`pito_aletleri.py`](pito_aletleri.py)'ya bak:

```python
# pito_aletleri.py
def kdv_ekle(fiyat, oran=0.20):
    return fiyat * (1 + oran)
```

Aynı klasördeki başka bir dosyadan:

```python
import pito_aletleri
print(pito_aletleri.kdv_ekle(100))      # 120.0

from pito_aletleri import kdv_ekle
print(kdv_ekle(100))
```

### `if __name__ == "__main__":` Sırrı Çözülüyor 🔓

Bir dosyayı `import` ettiğinde, içindeki **bütün kod çalışır.** Ama bazen dosyada sadece "test için" yazdığın kodlar vardır. Bunların import sırasında çalışmasını istemezsin.

```python
# pito_aletleri.py
def kdv_ekle(fiyat): ...

if __name__ == "__main__":
    # Sadece "python pito_aletleri.py" yazınca çalışır
    # Başkası import edince ÇALIŞMAZ
    print(kdv_ekle(100))
```

Python her dosyaya gizli bir isim etiketi takar:
- Dosyayı **doğrudan çalıştırırsan** → `__name__ = "__main__"`
- **Import edilirse** → `__name__ = "pito_aletleri"` (dosya adı)

### Paket: Çanta İçinde Bölmeler

Aletlerin çoğalınca klasörlere ayırırsın. İçinde `__init__.py` olan klasöre **paket** denir:

```
pito_aletleri/
├── __init__.py       ← "Bu klasör bir pakettir" der
├── matematik.py
└── metin.py
```

```python
from pito_aletleri.metin import buyut
```

---

## 🧰 Babanın Alet Çantası: Standart Kütüphane

Python **"piller dahil"** gelir. Hiçbir şey kurmadan kullanabileceğin yüzlerce alet var. En kullanışlıları:

| Alet | Ne işe yarar? | Örnek |
|---|---|---|
| 🎲 `random` | Zar at, kura çek, karıştır | `random.randint(1, 6)` |
| 📐 `math` | Matematik | `math.sqrt(2)`, `math.ceil(4.1)` |
| 📅 `datetime` | Tarih, saat | `date.today()`, `timedelta(days=7)` |
| ⏱️ `time` | Bekle, süre ölç | `time.sleep(1)` |
| 📁 `pathlib`, `os` | Dosya ve klasörler | [Dünya 09](../09-dosya-islemleri/)'da gördük |
| 🧩 `json`, `csv` | Veri formatları | [Dünya 09](../09-dosya-islemleri/)'da gördük |
| 🧮 `collections` | Süper veri yapıları | `Counter`, `defaultdict` |
| 🔁 `itertools` | Kombinasyon, permütasyon | `combinations("ABC", 2)` |
| 🔐 `secrets` | **Güvenli** rastgelelik | Şifre, token üretmek |
| 🔤 `string` | Hazır harf kümeleri | `string.ascii_letters` |

### ⭐ `collections.Counter`: Sayma Kalıbının Hazır Hali

[Dünya 06](../06-sozlukler-ve-kumeler/)'da elle yazdığımız sayma kalıbını hatırla. İşte hazırı:

```python
from collections import Counter
Counter("mississippi")                    # {'i': 4, 's': 4, 'p': 2, 'm': 1}
Counter(["elma", "armut", "elma"]).most_common(1)   # [('elma', 2)]
```

> 🤖 **Pito diyor ki:** Bir şeyi elle yazmadan önce **"Python'da bunun hazırı var mı?"** diye ara. Genelde vardır. 😄 Resmî belgeler: [docs.python.org/3/library](https://docs.python.org/3/library/)

---

## 🏪 Hırdavatçı: pip ve PyPI

Çantada olmayan aletler [PyPI](https://pypi.org)'da. **pip** ise oradan alet getiren kurye:

```bash
pip install requests           # İnternetle konuşma aleti (Dünya 18)
pip install pandas             # Veri analizi
pip list                       # Neler kurulu?
pip uninstall requests         # Kaldır
```

### 🎒 Her Projeye Ayrı Çanta: Sanal Ortam (venv)

> 🤖 **Pito:** A projemde `aletX`'in 1. sürümü lazım, B projemde 2. sürümü. İkisini aynı çantaya koyarsam karışır! 😵

Çözüm: **her projeye ayrı bir çanta.**

```bash
python -m venv .venv                  # Bu projeye özel çanta oluştur

# Çantayı aç (aktifleştir):
.venv\Scripts\activate                # Windows
source .venv/bin/activate             # Mac / Linux

pip install requests                  # Artık sadece BU çantaya kurulur
deactivate                            # Çantayı kapat
```

Terminalde satırın başında `(.venv)` görüyorsan çanta açık demektir.

### 📋 Çantanın Listesi: `requirements.txt`

Arkadaşın projeni indirdiğinde hangi aletlerin lazım olduğunu bilsin:

```bash
pip freeze > requirements.txt         # Çantadakileri listele, dosyaya yaz
pip install -r requirements.txt       # Listedeki her şeyi kur
```

---

## 🎒 Çantana Koy

```python
import modul                 modul.alet()
from modul import alet       alet()
import modul as kisa         kisa.alet()

if __name__ == "__main__":   # sadece doğrudan çalıştırılınca
    ...

# ❌ from x import *      ❌ dosyana random.py / math.py deme
```
```bash
python -m venv .venv  →  activate  →  pip install paket
pip freeze > requirements.txt          pip install -r requirements.txt
```

## 🏋️ Sıra Sende

1. ⭐ `random.choice` ile her çalıştırıldığında farklı bir "Pito'nun günün sözü"nü gösteren program yaz.
2. ⭐ `datetime` ile doğum gününe kaç gün kaldığını hesapla.
3. ⭐⭐ Kendi `geometri.py` modülünü yaz (daire alanı, dikdörtgen çevresi...), başka bir dosyadan import et. `if __name__ == "__main__":` ile test kodu ekle.
4. ⭐⭐ `Counter` ile bir metindeki en sık 5 kelimeyi bul.
5. ⭐⭐ `itertools.combinations` ile 5 kişilik bir gruptan kaç farklı 2'li takım çıkar, hepsini listele.
6. ⭐⭐⭐ Bir sanal ortam oluştur, içine `requests` kur, `pip freeze` ile `requirements.txt` üret.

## 🛠️ Dünyanın Projesi: Pito Çilingir 🔐

[`proje_cilingir.py`](proje_cilingir.py): Pito mahallede çilingir dükkânı açtı ama kapı değil, **şifre** yapıyor. `secrets` ve `string` aletleriyle kırılması imkânsız şifreler üretir, akılda kalan "kelime şifreleri" (`martı-simit-vapur-42`) yapar, ve getirdiğin şifrenin ne kadar sağlam olduğunu ölçer.

> 🤖 **Pito diyor ki:** Şifre için `random` değil `secrets` kullanıyoruz. `random` oyunlar için yeterince rastgele ama bir hacker onu tahmin edebilir. `secrets` ise güvenlik için yapılmıştır.

---

**➡️ Sonraki Dünya:** [⚔️ Karakter Yaratma Ekranı](../11-oop-temelleri/). Pito kendi "şablonlarını" yapmayı öğreniyor. Büyük bir eşik! 🚪
