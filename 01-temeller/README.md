# 📦 Dünya 01: Taşınma Günü
### Değişkenler ve Veri Tipleri

> 🧠 **Akılda Kalsın:** Değişken = **üstünde etiket olan bir koli.** Etiketi söylersen Pito içindekini getirir.

---

## 🎬 Sahne

Pito yeni eve taşınıyor. Her yer eşya dolu. Bir saat sonra:

> 🤖 **Pito:** Kitaplarımı nereye koymuştum? Bilgisayar kablosu nerede?! 😫
>
> Arkadaşı Deniz bir rulo bant ve bir kalem uzatıyor:
>
> **Deniz:** Her şeyi bir koliye koy, üstüne de **ne olduğunu yaz.** Sonra sadece etiketlere bakarsın.

İşte programlamanın ilk büyük fikri bu.

---

## 📦 Değişken = Etiketli Koli

```python
kitap_sayisi = 42
```

Bu satırı Pito şöyle okur:

```
   ┌─────────────────┐
   │  kitap_sayisi   │  ← etiket (değişkenin adı)
   ├─────────────────┤
   │                 │
   │       42        │  ← içindeki (değer)
   │                 │
   └─────────────────┘
```

- `=` işareti matematikteki "eşittir" **değil!** Anlamı: **"Sağdakini, soldaki etiketli koliye koy."**
- Sonra etiketi söylediğin her yerde Pito koliyi açıp içindekini getirir:

```python
print(kitap_sayisi)        # 42
print(kitap_sayisi + 8)    # 50
```

### Koli Değiştirmek

Koliyi boşaltıp içine başka bir şey koyabilirsin:

```python
kitap_sayisi = 42
kitap_sayisi = 45          # 3 kitap daha aldın. Eski 42 gitti!
kitap_sayisi = kitap_sayisi + 1   # Kolideki sayıya 1 ekle, geri koy → 46
```

> 🤖 **Pito diyor ki:** `kitap_sayisi = kitap_sayisi + 1` matematikte saçma görünür. Ama koli gibi düşün: *"Koliden sayıyı çıkar, 1 ekle, geri koy."* Gayet mantıklı!

---

## 🏷️ Etiket Yazma Kuralları

Pito biraz titizdir. Etiketlerde şu kurallara uymalısın:

| ✅ Olur | ❌ Olmaz | Neden? |
|---|---|---|
| `kitap_sayisi` | `kitap sayisi` | Boşluk olmaz, `_` kullan |
| `koli2` | `2koli` | Rakamla **başlayamaz** |
| `mutfak` | `mutfak-esyasi` | `-` çıkarma işaretidir |
| `yas` / `Yas` | | İkisi **farklı** kolilerdir! |
| | `if`, `for`, `print` | Bunlar Python'un ayrılmış kelimeleri |

> 🤖 **Pito diyor ki:** Etiketleri **anlamlı** yaz. `x = 42` yazarsan 3 gün sonra x'in ne olduğunu unutursun. `kitap_sayisi = 42` ise kendini anlatır. Python dünyasında kelimeler `alt_cizgi_ile` ayrılır (buna *snake_case* denir 🐍). Türkçe karakter (`ş, ğ, ı`) teknik olarak çalışır ama **kullanma**, ileride başka ülkeden biriyle çalışınca dert olur.

---

## 🧺 Kolilerin Türleri (Veri Tipleri)

Her kolinin içine farklı türde eşya konur. Pito türüne göre farklı davranır:

| Tür | Python adı | Koli örneği | Kod |
|---|---|---|---|
| 🔢 Tam sayı | `int` | Koli sayısı | `koli_sayisi = 25` |
| 🌡️ Ondalıklı sayı | `float` | Kolinin kilosu | `agirlik = 12.5` |
| 📝 Metin | `str` | Etiket yazısı | `oda = "Mutfak"` |
| ✅ Evet/Hayır | `bool` | Kırılacak mı? | `kirilacak = True` |
| 🕳️ Hiçbir şey | `None` | Henüz boş koli | `icerik = None` |

> 🪤 **Pito'nun Tuzağı:** Ondalık için **nokta** kullanılır, virgül değil! `12,5` değil `12.5`. Python Amerika'da doğdu. 🇺🇸
>
> Bir de `True` ve `False` **büyük harfle** başlar. `true` yazarsan Pito tanımaz.

Bir kolinin türünü merak edersen `type()` ile sorarsın:

```python
type(25)       # <class 'int'>
type("Mutfak") # <class 'str'>
```

---

## 🔄 Koliden Koliye Aktarma (Tip Dönüşümü)

**Çok önemli:** `"5"` ile `5` aynı şey **değildir!**

```
   "5"  →  üstüne 5 yazılmış bir kâğıt (metin)
    5   →  5 tane elma (sayı)
```

```python
print("5" + "5")    # "55"  → iki kâğıdı yan yana yapıştırdı!
print(5 + 5)        # 10    → elmaları topladı
print("5" + 5)      # ❌ TypeError: kâğıtla elma toplanmaz!
```

Dönüştürmek için:

```python
int("42")      # "42" metni → 42 sayısı
float("3.5")   # → 3.5
str(100)       # 100 sayısı → "100" metni
int(3.99)      # → 3   (dikkat: yuvarlamaz, virgülden sonrasını KESER!)
```

---

## 🙋 Kullanıcıya Soru Sormak: `input()`

```python
isim = input("Adın ne? ")
print("Hoş geldin", isim)
```

Pito soruyu ekrana yazar, sen cevap yazıp Enter'a basana kadar **bekler**, cevabını `isim` kolisine koyar.

> 🪤 **Pito'nun Tuzağı (en meşhuru!):** `input()` **her zaman metin** getirir. Kullanıcı `25` yazsa bile kolide `"25"` olur.
> ```python
> yas = input("Yaşın? ")       # "25"
> print(yas + 1)               # ❌ TypeError!
>
> yas = int(input("Yaşın? "))  # ✅ Önce sayıya çevir
> print(yas + 1)               # 26
> ```

---

## ✨ Güzel Yazdırmak: f-string

Kolilerin içindekini cümle içinde göstermenin en güzel yolu:

```python
oda = "Mutfak"
koli = 7
print(f"{oda} için {koli} koli hazır.")
# Mutfak için 7 koli hazır.
```

Tırnaktan önce `f` koy, süslü parantez `{ }` içine koli etiketini yaz. Pito etiketi içindekiyle değiştirir.

```python
fiyat = 1234.5678
print(f"Toplam: {fiyat:.2f} TL")   # Toplam: 1234.57 TL  (virgülden sonra 2 hane)
```

---

## 🎒 Çantana Koy

```python
koli = 10                 # Koliye koy
koli = koli + 5           # Al, değiştir, geri koy
a, b = 1, 2               # İki koliyi aynı anda doldur
a, b = b, a               # İki kolinin içini değiştir 🔄

int / float / str / bool / None   # Türler
type(koli)                        # Türünü sor
int("5")  str(5)  float("2.5")    # Dönüştür
yas = int(input("Yaş: "))         # Kullanıcıdan SAYI al
print(f"Merhaba {isim}")          # Güzel yazdır
```

## 🏋️ Sıra Sende

1. ⭐ `oda`, `koli_sayisi`, `kirilacak` adında üç değişken oluştur, f-string ile tek cümlede yazdır.
2. ⭐ Kullanıcıdan iki sayı al, toplamlarını yazdır. (İpucu: `int()` unutma!)
3. ⭐ `print("5" * 3)` ve `print(5 * 3)` dene. Fark ne? Neden?
4. ⭐⭐ Kullanıcıdan Celsius sıcaklık al, Fahrenheit'a çevir. (`F = C × 9/5 + 32`)
5. ⭐⭐ `a = 5`, `b = 10` iken, üçüncü bir koli kullanmadan içlerini değiştir.
6. ⭐⭐⭐ Kullanıcıdan saniye al, kaç saat, kaç dakika, kaç saniye olduğunu yazdır. (İpucu: `//` ve `%` operatörlerini [sonraki dünyada](../02-operatorler-ve-stringler/) göreceğiz, ama araştırmaktan çekinme!)

## 🛠️ Dünyanın Projesi: Taşınma Maliyeti Hesaplayıcı

[`proje_tasinma_hesaplayici.py`](proje_tasinma_hesaplayici.py): Kaç koli var, kaç kilometre gidilecek, kaçıncı kata çıkılacak? Pito nakliye ücretini hesaplayıp sana fiş kesiyor.

```bash
python proje_tasinma_hesaplayici.py
```

---

**➡️ Sonraki Dünya:** [🏪 Mahalle Bakkalı](../02-operatorler-ve-stringler/). Pito hesap yapmayı ve yazılarla oynamayı öğreniyor.
