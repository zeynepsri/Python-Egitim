# 🃏 Dünya 06: Çıkartma Albümü
### Sözlükler (dict) ve Kümeler (set)

> 🧠 **Akılda Kalsın:** Sözlük = **numaralı çıkartma albümü.** "7 numara kimdi?" diye sorarsın, sayfayı çevirmeden bulursun. Küme = **çiftleri ayıklanmış deste.** Aynı çıkartmadan 5 tane olsa da destede 1 tane sayılır.

---

## 🎬 Sahne

Pito'nun mahallede yeni tutkusu: **Efsane Robotlar Çıkartma Albümü** (180 çıkartma!).

> 🤖 **Pito:** 42 numara hangi robottu? Dur, listemde bakayım...
> ```python
> albüm = ["Demir Dev", "Paslı Pete", ..., "Volt Kız", ...]
> ```
> 🤖 **Pito:** 42'yi bulmak için 41 tane saymam lazım! Bir de bazı numaralar boş, liste kayıyor... 😵
>
> Mahalledeki takas ustası Ece gülüyor:
>
> **Ece:** Albüme bak Pito! Her kutunun üstünde **numarası** yazıyor. 42'yi istiyorsan direkt **42 yazan kutuya** bakarsın.

---

## 📒 Bölüm 1: Sözlük, Numaralı Kutular

Liste elemanları **sırayla** tutar (0, 1, 2...). Sözlük ise her elemana **kendi seçtiğin bir etiket** verir.

```python
albüm = {
    7: "Demir Dev",
    42: "Volt Kız",
    99: "Paslı Pete",
}
```

```
  ┌────────┬──────────────┐
  │ ANAHTAR│    DEĞER     │
  ├────────┼──────────────┤
  │    7   │ "Demir Dev"  │
  │   42   │ "Volt Kız"   │
  │   99   │ "Paslı Pete" │
  └────────┴──────────────┘
```

- Süslü parantez `{ }`
- Her eleman **`anahtar: değer`** çifti
- Anahtar **benzersizdir**: albümde iki tane 42 numaralı kutu olmaz.

Anahtar sayı olmak zorunda değil, en çok **metin** kullanılır:

```python
robot = {
    "ad": "Volt Kız",
    "guc": 87,
    "nadir_mi": True,
}
```

### Kutuya Bakmak

```python
albüm[42]             # "Volt Kız"
robot["guc"]          # 87
```

> 🪤 **Pito'nun Tuzağı:** Olmayan bir kutuya bakarsan Pito çöker:
> ```python
> albüm[150]            # ❌ KeyError: 150
> ```
> Güvenli yol `.get()`. Yoksa `None` ya da senin verdiğin varsayılanı döndürür:
> ```python
> albüm.get(150)                # None
> albüm.get(150, "Boş kutu")    # "Boş kutu"
> ```

### Kutuya Koymak, Değiştirmek, Boşaltmak

```python
albüm[150] = "Yıldız Kedi"    # Yeni kutu → eklendi
albüm[7] = "Demir Dev (Altın)" # Var olan kutu → değişti
del albüm[99]                  # Kutuyu sil
cikan = albüm.pop(42)          # Çıkar ve bana ver
```

Fark ettin mi? **Ekleme ve değiştirme aynı yazım.** Anahtar varsa değiştirir, yoksa ekler.

### Albümü Gezmek

```python
for numara in albüm:                   # Sadece anahtarlar
    print(numara)

for robot in albüm.values():           # Sadece değerler
    print(robot)

for numara, robot in albüm.items():    # İkisi birden ⭐ en çok kullanılan
    print(f"#{numara}: {robot}")
```

### 🧮 Sayma Kalıbı (Çok Önemli!)

Ece'nin elinde bir yığın çıkartma var. Hangisinden kaç tane?

```python
yigin = [7, 42, 7, 99, 7, 42]
sayac = {}

for numara in yigin:
    sayac[numara] = sayac.get(numara, 0) + 1

print(sayac)    # {7: 3, 42: 2, 99: 1}
```

Okunuşu: *"Bu numaradan şimdiye kadar kaç tane saydım? (Hiç saymadıysam 0.) Bir ekle, geri yaz."* Kelime saymak, oy saymak, ne olursa olsun bu kalıbı kullanırsın.

### Kutunun İçinde Kutu

```python
koleksiyon = {
    "Pito": {"sayfa": 12, "eksik": 34},
    "Ece":  {"sayfa": 18, "eksik": 3},
}
koleksiyon["Ece"]["eksik"]    # 3
```

Gerçek hayattaki verilerin (JSON, web API'leri) neredeyse hepsi bu şekildedir. Dünya 09 ve 18'de çok göreceğiz.

---

## 🎴 Bölüm 2: Küme, Çiftsiz Deste

> 🤖 **Pito:** Ece, bende 50 çıkartma var ama kaç **farklı** çıkartma var bilmiyorum, çoğu çift!
>
> **Ece:** Kümeye at, çiftler kendiliğinden kaybolur.

```python
elimdekiler = [7, 42, 7, 99, 7, 42, 13]
farkli = set(elimdekiler)
print(farkli)        # {7, 42, 99, 13}  → çiftler gitti!
print(len(farkli))   # 4
```

Küme:
- Süslü parantez ama **iki nokta yok**: `{7, 42, 99}`
- **Tekrar yok**: aynı şeyden bir tane olur
- **Sıra yok**: `kume[0]` diye bir şey yok

> 🪤 **Pito'nun Tuzağı:** Boş küme `{}` diye yazılmaz! `{}` boş **sözlük** oluşturur. Boş küme: `set()`

### Takas Matematiği (Küme İşlemleri) ✨

İşte kümelerin süper gücü. Pito ve Ece takas yapacak:

```python
pito = {1, 2, 3, 4, 5}
ece  = {4, 5, 6, 7}
```

| İşlem | İşaret | Soru | Sonuç |
|---|---|---|---|
| Kesişim | `pito & ece` | İkimizde de hangileri var? | `{4, 5}` |
| Birleşim | `pito \| ece` | İkimiz toplam hangilerine sahibiz? | `{1,2,3,4,5,6,7}` |
| Fark | `ece - pito` | Ece'de olup bende **olmayanlar** | `{6, 7}` ← takasta bunları isterim! |
| Simetrik fark | `pito ^ ece` | Sadece birimizde olanlar | `{1,2,3,6,7}` |

```
       Pito          Ece
     ┌───────┐   ┌───────┐
     │ 1 2 3 │4 5│ 6 7   │
     └───────┘   └───────┘
              ▲
          kesişim
```

```python
kume.add(8)           # ekle
kume.discard(8)       # sil (yoksa da hata vermez)
42 in kume            # var mı? (listeden ÇOK daha hızlı ⚡)
```

---

## 🤔 Hangisini Ne Zaman?

| Durumun | Kullan |
|---|---|
| Sıra önemli, değişecek | 🎧 `list` |
| Sıra önemli, asla değişmeyecek | 💿 `tuple` |
| Bir şeyi **isimle/etiketle** bulacağım | 📒 `dict` |
| Tekrarsız olsun, "var mı?" diye çok soracağım | 🎴 `set` |

---

## 🎒 Çantana Koy

```python
d = {"a": 1, "b": 2}
d["a"]   d.get("x", 0)            # oku (güvenli olan get)
d["c"] = 3                        # ekle / değiştir
del d["a"]   d.pop("b")           # sil
d.keys()  d.values()  d.items()   # gez
"a" in d                          # anahtar var mı?
sayac[x] = sayac.get(x, 0) + 1    # sayma kalıbı ⭐

s = {1, 2, 3}     bos = set()     set(liste)  # tekrarları sil
a & b   a | b   a - b   a ^ b     # kesişim, birleşim, fark, simetrik
s.add(x)   s.discard(x)   x in s
```

## 🏋️ Sıra Sende

1. ⭐ Kendini anlatan bir sözlük yap (ad, yaş, şehir, hobiler listesi). f-string ile yazdır.
2. ⭐ `{"Ali": 78, "Ayşe": 94, "Can": 88}` sözlüğünden en yüksek notu alanı bul.
3. ⭐⭐ Bir cümledeki her kelimenin kaç kez geçtiğini say.
4. ⭐⭐ Mini İngilizce-Türkçe sözlük: kullanıcı kelime yazsın, anlamını söyle; yoksa "Bilmiyorum, öğretir misin?" deyip anlamını sor ve sözlüğe ekle.
5. ⭐⭐ İki arkadaşın sevdiği filmlerden: ortak olanlar, sadece birinin sevdikleri.
6. ⭐⭐⭐ Bir metinde en sık geçen 3 harfi bul (boşlukları sayma).

## 🛠️ Dünyanın Projesi: Takas Asistanı

[`proje_takas_asistani.py`](proje_takas_asistani.py): Pito'nun albümü bir sözlük, elindeki çıkartmalar bir liste. Asistan sana **kaç tane eksiğin kaldığını**, **hangi çiftlerin olduğunu** söylüyor, bir arkadaşının elindekileri girince de **adil bir takas önerisi** çıkarıyor. Hepsi küme işlemleriyle!

---

**➡️ Sonraki Dünya:** [🍳 Pito'nun Mutfağı](../07-fonksiyonlar/). Pito tarif yazmayı öğreniyor.
