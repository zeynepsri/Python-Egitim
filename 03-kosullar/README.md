# 🚦 Dünya 03: Yol Ayrımı
### Koşullar: if / elif / else

> 🧠 **Akılda Kalsın:** `if` = **yol ayrımındaki tabela.** Pito tabelayı okur, şart tutuyorsa o yola girer, tutmuyorsa diğerine.

---

## 🎬 Sahne

Pito bisikletiyle yola çıktı. Bir yol ayrımına geldi. Tabelada şöyle yazıyor:

```
            🌧️ Yağmur yağıyorsa  →  ☕ Kafeye gir
           /
  🚲 Pito ─
           \
            ☀️ Yağmıyorsa        →  🏞️ Parka devam et
```

> 🤖 **Pito:** Şimdiye kadar yazdığım programlar hep **dümdüz** gidiyordu. Yukarıdan aşağı, satır satır. Hiç karar vermiyordum! Ama gerçek hayat yol ayrımlarıyla dolu.

---

## 🪧 İlk Tabela: `if`

```python
yagmur_var = True

if yagmur_var:
    print("☕ Kafeye giriyorum")
    print("Bir de sıcak çikolata alayım")

print("🚲 Yola devam")   # Bu her durumda çalışır
```

Okunuşu: **"Eğer yağmur varsa, şunları yap."**

Üç kural:
1. `if`'ten sonra bir **şart** gelir (cevabı `True` ya da `False` olan bir soru).
2. Satır **iki nokta `:`** ile biter.
3. O yola ait kodlar **içeriden** (4 boşluk) başlar.

> 🪤 **Pito'nun Tuzağı:** Girinti (içeriden başlamak) Python'da **süs değil, kuraldır!** İçeride olan satırlar o yola aittir. Bir satırı yanlışlıkla dışarı yazarsan, şart ne olursa olsun çalışır. Girinti hiç yoksa `IndentationError` alırsın.
> ```python
> if yagmur_var:
> print("Kafe")        # ❌ IndentationError: expected an indented block
> ```

---

## 🔀 İki Yol: `else`

"Değilse" yolu:

```python
if yagmur_var:
    print("☕ Kafeye gir")
else:
    print("🏞️ Parka git")
```

İki yoldan **sadece biri** çalışır, asla ikisi birden.

---

## 🛣️ Çok Yol: `elif`

Bazen yol ayrımında ikiden fazla yol vardır. `elif` = "else if" = **"o değilse, bu mu?"**

```python
sicaklik = 18

if sicaklik > 30:
    print("🏖️ Denize git")
elif sicaklik > 20:
    print("🏞️ Parka git")
elif sicaklik > 10:
    print("☕ Kafede otur")
else:
    print("🏠 Evde kal, battaniye 🧣")
```

Pito tabelaları **yukarıdan aşağı** okur ve **ilk uyan yola** girer. Gerisine bakmaz bile.

> 🪤 **Pito'nun Tuzağı:** Sıralama önemli! Şunu dene:
> ```python
> sicaklik = 35
> if sicaklik > 10:
>     print("Kafe")       # 35 > 10 doğru → buraya girdi!
> elif sicaklik > 30:
>     print("Deniz")      # Asla çalışmaz 😢
> ```
> **En dar şartı en üste yaz.**

---

## 🔗 Birleşik Şartlar

Önceki dünyadaki `and`, `or`, `not` burada parlıyor:

```python
yas = 20
ehliyet = True

if yas >= 18 and ehliyet:
    print("🚗 Arabayı kullanabilirsin")

if gun == "Cumartesi" or gun == "Pazar":
    print("😴 Hafta sonu!")

if not yagmur_var:
    print("☀️ Şemsiye gerekmez")
```

Python'a özel güzel bir yazım:
```python
if 18 <= yas <= 65:     # "yaş 18 ile 65 arasında mı?"
```

---

## 🫥 "Boş" Şeyler False Sayılır

Pito bazı şeylere kendiliğinden "yok sayılır" der:

| Değer | Pito'ya göre |
|---|---|
| `0`, `0.0` | False |
| `""` (boş metin) | False |
| `[]`, `{}` (boş liste/sözlük) | False |
| `None` | False |
| Geri kalan **her şey** | True |

```python
isim = input("Adın: ")
if not isim:
    print("Adını yazmadın! 😤")
```

---

## ⚡ Tek Satırlık Tabela

Basit durumlar için kısa yazım:

```python
durum = "reşit" if yas >= 18 else "reşit değil"
```

---

## 🎛️ Bir Sürü Seçenek: `match`

Bir değeri birçok olasılıkla karşılaştırırken `if-elif` zinciri uzar. Python 3.10'dan beri asansör düğmesi gibi çalışan `match` var:

```python
tus = input("Kat seç (0-3): ")

match tus:
    case "0":
        print("🏪 Zemin kat: Market")
    case "1" | "2":                 # | = "veya"
        print("👕 Giyim katları")
    case "3":
        print("🍔 Yemek katı")
    case _:                         # _ = "hiçbiri değilse"
        print("❓ Böyle bir kat yok")
```

---

## 🎒 Çantana Koy

```python
if sart:
    ...
elif baska_sart:
    ...
else:
    ...

and  or  not            # birleştir
18 <= yas <= 65         # aralık kontrolü
x = "a" if sart else "b"

match deger:
    case "a" | "b": ...
    case _: ...

# Unutma: iki nokta (:) + 4 boşluk girinti
# Unutma: en dar şart en üstte
```

## 🏋️ Sıra Sende

1. ⭐ Kullanıcının girdiği sayı pozitif mi, negatif mi, sıfır mı?
2. ⭐ Şifre kontrolü: kullanıcı `pito123` yazarsa "Hoş geldin", yoksa "Hatalı şifre".
3. ⭐⭐ Girilen yıl **artık yıl** mı? (4'e bölünür VE 100'e bölünmez; VEYA 400'e bölünür.)
4. ⭐⭐ Üç sayının en büyüğünü `max()` kullanmadan bul.
5. ⭐⭐ Vize (%40) ve final (%60) notundan ortalama hesapla, harf notu ver (AA, BA, BB...). Final 50'nin altındaysa ortalama kaç olursa olsun "kaldı".
6. ⭐⭐⭐ Taş-kâğıt-makas: Kullanıcı ve bilgisayarın seçimini al (bilgisayarınki için `import random` ve `random.choice(["taş", "kağıt", "makas"])`), kimin kazandığını bul.

## 🛠️ Dünyanın Projesi: Kapalıçarşı'dan Kaçış

[`proje_kapalicarsi_macerasi.py`](proje_kapalicarsi_macerasi.py): Pito Kapalıçarşı'da kayboldu! **Kendi maceranı seç** tarzı bir oyun: her yol ayrımında sen karar veriyorsun. Bazı yollar çıkışa çıkıyor, bazıları... bir halı dükkânına. 🧞

```bash
python proje_kapalicarsi_macerasi.py
```

---

**➡️ Sonraki Dünya:** [🏋️ Spor Salonu](../04-donguler/). Pito tekrar etmeyi öğreniyor (ve terliyor).
