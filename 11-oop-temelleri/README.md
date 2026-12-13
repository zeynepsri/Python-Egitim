# ⚔️ Dünya 11: Karakter Yaratma Ekranı
### Nesne Yönelimli Programlama: Sınıflar ve Nesneler

> 🧠 **Akılda Kalsın:** Sınıf = **karakter yaratma ekranı** (şablon). Nesne = **o ekrandan çıkan kahraman.** Bir şablondan istediğin kadar kahraman yaratırsın, her birinin canı, gücü, adı kendine ait.

---

## 🎬 Sahne

Pito bir RPG oyunu yazıyor. Kahramanları sözlüklerle tutuyor:

```python
sovalye = {"ad": "Ayşe", "can": 100, "guc": 15}
buyucu  = {"ad": "Pito", "can": 70,  "guc": 25}

def saldir(saldiran, hedef):
    hedef["can"] -= saldiran["guc"]
```

> 🤖 **Pito:** Çalışıyor ama... 50 karakterim olunca her birine aynı anahtarları elle yazmam lazım. Biri `"guc"` yerine `"güç"` yazarsa her şey bozulur. Ve `saldir` fonksiyonu ortada bir yerde, karakterle bir bağı yok. 😩
>
> 🎮 **Oyun tasarımcısı Mert:** Oyunlardaki **karakter yaratma ekranını** düşün. Ekran bir **şablon:** her karakterin adı, canı, gücü olur, her karakter saldırabilir, iyileşebilir. Sen sadece "yeni karakter" dersin, ekran gerisini halleder.

---

## 🏗️ Şablonu Tasarla: `class`

```python
class Kahraman:
    def __init__(self, ad, can, guc):
        self.ad = ad
        self.can = can
        self.guc = guc
```

```
  ┌──────── Kahraman (ŞABLON) ────────┐
  │  Her kahramanın olur:             │
  │    • ad                           │
  │    • can                          │
  │    • guc                          │
  └───────────────────────────────────┘
```

- `class Kahraman:` → **"Kahraman adında bir şablon tasarlıyorum."** (Sınıf isimleri **BüyükHarfle** başlar.)
- `__init__` → **Yaratılış anı.** "Yeni karakter" butonuna basınca otomatik çalışır.
- `self` → **"Şu an yaratılan karakterin kendisi."**

## 🧙 Şablondan Kahraman Yarat: Nesne

```python
ayse = Kahraman("Ayşe", 100, 15)
pito = Kahraman("Pito", 70, 25)

print(ayse.ad)      # Ayşe
print(pito.can)     # 70
```

```
   ayse                    pito
  ┌──────────────┐       ┌──────────────┐
  │ ad  = "Ayşe" │       │ ad  = "Pito" │
  │ can = 100    │       │ can = 70     │
  │ guc = 15     │       │ guc = 25     │
  └──────────────┘       └──────────────┘
   Aynı şablon, farklı kahramanlar
```

> 🤖 **Pito diyor ki:** `self` en kafa karıştıran kısım, biliyorum. Şöyle düşün: şablon yazılırken henüz hiçbir kahraman yok. "Ayşe'nin canı" diyemezsin çünkü Ayşe daha yaratılmadı! O yüzden **"kim yaratılırsa onun canı"** demek için `self.can` yazarsın. `Kahraman("Ayşe", ...)` dediğinde `self` = Ayşe olur.

> 🪤 **Pito'nun Tuzağı:** `__init__`'in iki yanında **ikişer** alt çizgi var: `__init__`. Tek yazarsan (`_init_`) yaratılış anı hiç çalışmaz ve `TypeError: Kahraman() takes no arguments` hatası alırsın.

---

## ⚡ Yetenekler: Metotlar

Karakterler sadece bilgi taşımaz, bir şeyler **yapar**. Sınıfın içindeki fonksiyonlara **metot** denir:

```python
class Kahraman:
    def __init__(self, ad, can, guc):
        self.ad = ad
        self.can = can
        self.guc = guc

    def saldir(self, hedef):
        hedef.can -= self.guc
        print(f"⚔️ {self.ad}, {hedef.ad}'e {self.guc} hasar verdi!")

    def iyiles(self, miktar=20):
        self.can += miktar
        print(f"💚 {self.ad} iyileşti. Can: {self.can}")

    def hayatta_mi(self):
        return self.can > 0
```

```python
ayse.saldir(pito)       # ⚔️ Ayşe, Pito'e 15 hasar verdi!
pito.iyiles()           # 💚 Pito iyileşti. Can: 75
```

> 🤖 **Pito diyor ki:** Fark ettin mi? Metotların ilk parametresi **her zaman `self`**, ama çağırırken onu **yazmıyorsun.** `ayse.saldir(pito)` dediğinde Python arka planda `Kahraman.saldir(ayse, pito)` yapıyor. Noktanın solundaki şey otomatik olarak `self` oluyor.

Artık veri (`can`, `guc`) ve davranış (`saldir`, `iyiles`) **aynı yerde.** Buna **kapsülleme** (encapsulation) denir: her şey kahramanın kendi "kapsülünde".

---

## 🌍 Herkesin Ortak Bilgisi: Sınıf Niteliği

Bazı bilgiler bir kahramana değil, **bütün oyuna** aittir:

```python
class Kahraman:
    MAX_SEVIYE = 50              # Sınıf niteliği: herkes için aynı
    yaratilan_sayisi = 0

    def __init__(self, ad):
        self.ad = ad             # Nesne niteliği: her kahramana özel
        Kahraman.yaratilan_sayisi += 1
```

---

## 🪪 Karakter Kartı: `__str__`

```python
print(ayse)     # <__main__.Kahraman object at 0x7f8b...>  😕 Bu ne?
```

Python nesneyi nasıl yazdıracağını bilmiyor. Ona öğretelim:

```python
class Kahraman:
    ...
    def __str__(self):
        return f"🛡️ {self.ad} | ❤️ {self.can} | ⚔️ {self.guc}"

print(ayse)     # 🛡️ Ayşe | ❤️ 100 | ⚔️ 15  😍
```

Bu iki alt çizgili metotlara **"dunder"** (double underscore) ya da **sihirli metot** denir. [Sonraki dünyada](../12-oop-ileri/) daha fazlasını göreceğiz.

---

## 🔒 Hile Koruması: Kapsülleme

Oyuncu şunu yapmasın:

```python
ayse.can = 999999     # 😈 Hile!
```

Python'da kesin bir kilit yok ama bir **gelenek** var: `_` ile başlayan nitelik **"dokunma, iç kullanım"** demektir:

```python
class Kahraman:
    def __init__(self, ad, can):
        self.ad = ad
        self._can = can                 # "Bunu doğrudan değiştirme"

    def hasar_al(self, miktar):
        self._can = max(0, self._can - miktar)   # Can asla eksiye düşmesin

    def iyiles(self, miktar):
        self._can = min(100, self._can + miktar) # Can asla 100'ü geçmesin
```

Değişiklikler **kontrollü metotlar** üzerinden yapılınca, kurallar (can 0-100 arası) hep korunur.

---

## 🎒 Karakterin Çantası: Nesneler İçinde Nesneler

```python
class Esya:
    def __init__(self, ad, bonus):
        self.ad = ad
        self.bonus = bonus

class Kahraman:
    def __init__(self, ad):
        self.ad = ad
        self.envanter = []               # Esya nesnelerinden oluşan liste

    def al(self, esya):
        self.envanter.append(esya)

ayse.al(Esya("Ateş Kılıcı 🔥", 10))
```

Bir kahramanın içinde eşyalar, bir takımın içinde kahramanlar... Gerçek programlar böyle **nesnelerden oluşan nesnelerle** kurulur.

---

## 🤔 Neden Bu Kadar Uğraş?

| Sözlüklerle | Sınıflarla |
|---|---|
| `karakter["guc"]` / `karakter["güç"]` → yazım hatası = sessiz bug | `karakter.guc` → yanlış yazarsan anında hata |
| Fonksiyonlar ortada dağınık | Yetenekler karakterin içinde |
| Kural (can ≥ 0) her yerde ayrı ayrı kontrol | Kural tek yerde, metodun içinde |
| 10 tür karakter = karmaşa | Şablon + [kalıtım](../12-oop-ileri/) = düzen |

---

## 🎒 Çantana Koy

```python
class Sablon:
    ORTAK = 0                          # sınıf niteliği

    def __init__(self, a, b):          # yaratılış anı
        self.a = a                     # nesne niteliği
        self._gizli = b                # "dokunma" geleneği

    def metot(self, x):                # yetenek (ilk parametre HEP self)
        return self.a + x

    def __str__(self):                 # print() ile nasıl görünsün
        return f"Sablon({self.a})"

nesne = Sablon(1, 2)                   # yarat
nesne.a       nesne.metot(5)           # kullan (self yazılmaz!)
```

## 🏋️ Sıra Sende

1. ⭐ `Dikdortgen` sınıfı: `en`, `boy`; `alan()`, `cevre()`, `kare_mi()` metotları.
2. ⭐ `Ogrenci` sınıfı: `ad`, `notlar` listesi; `not_ekle(n)`, `ortalama()` metotları ve güzel bir `__str__`.
3. ⭐⭐ `Araba` sınıfı: `km` başta 0. `yol_al(km)` metodu km'yi artırsın, negatif km verilirse `ValueError` fırlatsın.
4. ⭐⭐ `Kahraman` sınıfına `seviye` ve `tecrube` ekle. Her 100 tecrübede seviye atlasın, seviye atlayınca gücü artsın.
5. ⭐⭐⭐ `Kitap` ve `Kutuphane` sınıfları: kütüphaneye kitap eklensin, yazara göre arama yapılsın, toplam sayfa sayısı hesaplansın.

## 🛠️ Dünyanın Projesi: Pito'nun Arenası ⚔️

[`proje_rpg_arena.py`](proje_rpg_arena.py): Kendi kahramanını yarat (Şövalye 🛡️, Büyücü 🧙 ya da Okçu 🏹), arenaya çık! Canavarlar sırayla geliyor: sıra tabanlı savaş, kritik vuruşlar, iksirler, tecrübe ve seviye atlama. Her şey `Kahraman`, `Canavar` ve `Iksir` sınıflarıyla.

---

**➡️ Sonraki Dünya:** [🚗 Araba Fabrikası](../12-oop-ileri/). Şablonlardan şablon türetmeyi öğreniyoruz.
