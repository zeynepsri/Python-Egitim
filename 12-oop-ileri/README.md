# 🚗 Dünya 12: Araba Fabrikası
### Kalıtım, Polimorfizm, Soyut Sınıflar, property, dataclass

> 🧠 **Akılda Kalsın:** **Her araç korna çalar, ama her korna farklıdır.** Ortak olanı bir kere yaz (kalıtım), farklı olanı her araç kendi yapsın (polimorfizm).

---

## 🎬 Sahne

Pito, Bursa'daki bir araç fabrikasında stajyer mühendis. İlk gün şef mühendis Zeynep Hanım bir dosya veriyor.

> 🤖 **Pito:** Otomobil, motosiklet ve kamyon için üç sınıf yazdım. Üçünde de `marka`, `model`, `yil`, `km`, `calistir()`, `yol_al()`... **Aynı kod üç kere!** 😓
>
> 👩‍🔧 **Zeynep Hanım:** Fabrikada her araç için şasiyi sıfırdan mı tasarlıyoruz sence? Ortak bir **ana şasi** var. Otomobil onun üstüne 4 kapı ekler, motosiklet 2 tekerlek, kamyon dorse. Ana şasiyi değiştirirsek hepsi birden güncellenir.

---

## 🧬 Kalıtım: Ana Şasiden Türetmek

```python
class Arac:                                   # 👨 Ana şasi (üst sınıf)
    def __init__(self, marka, model):
        self.marka = marka
        self.model = model
        self.km = 0

    def yol_al(self, mesafe):
        self.km += mesafe

    def korna(self):
        return "Düt!"


class Otomobil(Arac):                         # 👶 Arac'tan türüyor
    pass


araba = Otomobil("Togg", "T10X")
araba.yol_al(50)                              # Arac'tan miras aldı!
print(araba.km)                               # 50
```

`class Otomobil(Arac):` okunuşu: **"Otomobil bir Araç'tır, Araç'ın her şeyine sahiptir."**

```
              ┌─────────────┐
              │    Arac     │  marka, model, km
              │             │  yol_al(), korna()
              └──────┬──────┘
         ┌───────────┼────────────┐
   ┌─────┴─────┐ ┌───┴───────┐ ┌──┴──────┐
   │ Otomobil  │ │Motosiklet │ │ Kamyon  │
   │ +kapi_sayi│ │ +kask_var │ │ +yuk_ton│
   └───────────┘ └───────────┘ └─────────┘
```

### Kendi Özelliğini Eklemek: `super()`

```python
class Kamyon(Arac):
    def __init__(self, marka, model, kapasite_ton):
        super().__init__(marka, model)        # Önce ana şasiyi kur
        self.kapasite_ton = kapasite_ton      # Sonra dorseyi ekle
        self.yuk = 0
```

`super()` = **"üst sınıfım."** "Ana şasinin kurulumunu yap, ben üstüne ekleyeceğim" demek.

> 🪤 **Pito'nun Tuzağı:** `super().__init__(...)` çağırmayı unutursan ana şasi hiç kurulmaz. `self.km` yoktur ve `AttributeError: 'Kamyon' object has no attribute 'km'` alırsın.

### Farklı Davranmak: Metodu Ezmek (Override)

```python
class Motosiklet(Arac):
    def korna(self):                          # Arac'ın kornasını EZ
        return "Bip bip! 🛵"

class Kamyon(Arac):
    def korna(self):
        return "DÖÖÖÖÖT! 🚛"
```

---

## 🎭 Polimorfizm: Aynı Soru, Farklı Cevap

*Polimorfizm* = "çok biçimlilik". Kulağa korkutucu geliyor ama fikir çok basit:

```python
otopark = [Otomobil("Fiat", "Egea"), Motosiklet("Honda", "PCX"), Kamyon("BMC", "Pro", 20)]

for arac in otopark:
    print(arac.korna())
# Düt!
# Bip bip! 🛵
# DÖÖÖÖÖT! 🚛
```

Döngü, aracın **ne olduğunu sormuyor.** Sadece "korna çal" diyor, her araç **kendi bildiği gibi** çalıyor. Yarın fabrikaya `Otobus` eklensen, bu döngüye **dokunmana gerek yok.** İşte gücü bu.

```python
isinstance(araba, Otomobil)   # True
isinstance(araba, Arac)       # True  → her otomobil bir araçtır
issubclass(Kamyon, Arac)      # True
```

---

## 📐 Soyut Sınıf: "Bu Bir Kavram, Üretilmez"

"Araç" diye bir şey sokakta göremezsin. Ya otomobildir ya kamyon. `Arac` **kavramdır**, doğrudan üretilmemeli. Üstelik her araç **mutlaka** kendi yakıt tüketimini hesaplamalı:

```python
from abc import ABC, abstractmethod

class Arac(ABC):                               # ABC = Abstract Base Class
    @abstractmethod
    def yakit_tuketimi(self, km):              # "Her alt sınıf bunu YAZMAK ZORUNDA"
        ...

class Otomobil(Arac):
    def yakit_tuketimi(self, km):
        return km * 0.06

Arac()          # ❌ TypeError: Can't instantiate abstract class
```

> 🤖 **Pito diyor ki:** Soyut sınıf bir **sözleşmedir.** "Bana araç diyorsan, yakıt tüketimini hesaplayabilmek zorundasın." Bunu unutan stajyerin kodu fabrikadan çıkmadan hata verir.

---

## 🎛️ `@property`: Akıllı Gösterge Paneli

Kilometre sayacını geri sarmak yasak! Ama `araba.km = 0` yazmayı kim engelleyecek?

```python
class Arac:
    def __init__(self):
        self._km = 0

    @property
    def km(self):                             # Okurken bu çalışır
        return self._km

    @km.setter
    def km(self, yeni):                       # Yazarken bu çalışır
        if yeni < self._km:
            raise ValueError("🚨 Kilometre geri sarılamaz!")
        self._km = yeni

    @property
    def ikinci_el_degeri(self):              # Hesaplanan gösterge (sadece okunur)
        return max(0, 1_000_000 - self._km * 2)
```

```python
araba.km = 5000          # ✅ setter çalıştı
araba.km = 100           # ❌ ValueError: geri sarılamaz
araba.ikinci_el_degeri   # Parantez yok! Nitelik gibi okunur
```

Dışarıdan bakan normal bir nitelik görür, ama arkada **kontrol** var.

---

## 🏭 `@classmethod` ve `@staticmethod`

```python
class Otomobil(Arac):
    @classmethod
    def ruhsattan(cls, metin):                # Alternatif üretim hattı
        marka, model = metin.split("/")
        return cls(marka, model)              # cls = Otomobil sınıfının kendisi

    @staticmethod
    def plaka_gecerli_mi(plaka):              # Sınıfla ilgili yardımcı, self'e ihtiyacı yok
        return len(plaka.replace(" ", "")) in (7, 8)

araba = Otomobil.ruhsattan("Renault/Clio")
Otomobil.plaka_gecerli_mi("34 ABC 123")       # True
```

| Tür | İlk parametre | Ne zaman? |
|---|---|---|
| Normal metot | `self` (nesne) | Nesnenin verisiyle çalışacaksa |
| `@classmethod` | `cls` (sınıf) | Farklı yollarla nesne **üretmek** için |
| `@staticmethod` | yok | Sınıfla ilgili ama ne nesneye ne sınıfa ihtiyacı olan yardımcı |

---

## ✨ Sihirli Metotlar: Operatörlere Anlam Ver

```python
class Filo:
    def __init__(self):
        self.araclar = []

    def __len__(self):                 # len(filo)
        return len(self.araclar)

    def __contains__(self, plaka):     # "34 ABC 12" in filo
        return any(a.plaka == plaka for a in self.araclar)

    def __iter__(self):                # for arac in filo:
        return iter(self.araclar)

    def __add__(self, diger):          # filo1 + filo2
        yeni = Filo()
        yeni.araclar = self.araclar + diger.araclar
        return yeni
```

| Metot | Tetikleyen |
|---|---|
| `__str__` | `print(x)` |
| `__repr__` | Geliştirici görünümü |
| `__len__` | `len(x)` |
| `__eq__`, `__lt__` | `==`, `<` (sıralama) |
| `__add__` | `+` |
| `__contains__` | `in` |
| `__iter__` | `for ... in x` |
| `__getitem__` | `x[0]` |

---

## 📋 `@dataclass`: Hızlı Üretim Hattı

Sadece veri taşıyan sınıflar için `__init__`, `__repr__`, `__eq__`'yu elle yazmak sıkıcı:

```python
from dataclasses import dataclass, field

@dataclass
class Parca:
    ad: str
    fiyat: float
    stok: int = 0
    uyumlu_modeller: list[str] = field(default_factory=list)

p = Parca("Fren balatası", 850.0, 12)
print(p)     # Parca(ad='Fren balatası', fiyat=850.0, stok=12, uyumlu_modeller=[])
```

Tip ipuçlarıyla (`ad: str`) alanları yazıyorsun, gerisini dataclass hallediyor. ⚡

> 🪤 **Pito'nun Tuzağı:** Liste gibi değiştirilebilir varsayılanlar için `= []` değil `field(default_factory=list)` yaz. Yoksa bütün parçalar aynı listeyi paylaşır. ([Dünya 07](../07-fonksiyonlar/)'deki tuzağın aynısı!)

---

## 🎒 Çantana Koy

```python
class Alt(Ust):                        # kalıtım
    def __init__(self, a, b):
        super().__init__(a)            # üst kurulumu UNUTMA
        self.b = b
    def metot(self): ...               # override

isinstance(x, Sinif)   issubclass(A, B)

from abc import ABC, abstractmethod    # soyut sınıf = sözleşme
@property / @x.setter                  # kontrollü nitelik
@classmethod def f(cls, ...)           # alternatif üretim
@staticmethod def f(...)               # yardımcı
__str__ __len__ __eq__ __lt__ __add__ __contains__ __iter__

@dataclass                             # veri sınıfı kısayolu
field(default_factory=list)
```

## 🏋️ Sıra Sende

1. ⭐ `Hayvan` sınıfından `Kedi`, `Kopek`, `Inek` türet. Hepsi `ses()` metodunu farklı yapsın, tek döngüde hepsini konuştur.
2. ⭐⭐ `Sekil` soyut sınıfı (`alan()`, `cevre()` soyut). `Kare`, `Daire`, `Ucgen` türet. Şekilleri alana göre sırala.
3. ⭐⭐ `Calisan` → `Muhendis`, `Yonetici`. Her biri `maas_hesapla()`'yı farklı uygulasın.
4. ⭐⭐ `Para` sınıfı: `+`, `-`, `==`, `<` çalışsın; farklı para birimlerini toplamaya çalışınca `ValueError` versin.
5. ⭐⭐⭐ `Sicaklik` sınıfı: `celsius` property'si (-273.15 altına inemez), `fahrenheit` ve `kelvin` hesaplanan property'ler. Bir de `@classmethod` `fahrenheitten(f)`.

## 🛠️ Dünyanın Projesi: Pito Rent a Car 🚙

[`proje_arac_kiralama/`](proje_arac_kiralama/): **Birden fazla dosyadan oluşan** ilk projemiz.

```
proje_arac_kiralama/
├── araclar.py   → Arac (soyut), Otomobil, Motosiklet, Karavan + Musteri (dataclass)
├── filo.py      → Filo: kiralama, iade, arama, JSON'a kaydetme
└── main.py      → Menü
```

Her araç türü günlük ücretini, depozitosunu ve ehliyet şartını **farklı hesaplıyor** (polimorfizm). Kilometre sayacı geri sarılamıyor (property). Filo `len()`, `in` ve `for` ile çalışıyor (sihirli metotlar).

```bash
cd proje_arac_kiralama
python main.py
```

---

**➡️ Sonraki Dünya:** [🥙 Döner Ustası](../13-comprehension-iterator-generator/). Bölge 3'e hoş geldin, artık profesyonel tekniklere geçiyoruz! 🔴
