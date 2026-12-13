# 🏪 Dünya 02: Mahalle Bakkalı
### Operatörler ve Metinler (String)

> 🧠 **Akılda Kalsın:** Metin = **ipe dizilmiş harf boncukları.** Her boncuğun bir sıra numarası var ve sayma **0'dan** başlar.

---

## 🎬 Sahne

Pito, mahallenin bakkalı Hasan Amca'nın yanında çıraklığa başladı.

> 👴 **Hasan Amca:** Evladım, bu dükkânda iki şey önemli: **hesap** ve **etiket.** Hesabı şaşırırsan zarar ederiz, etiketi yanlış yazarsan müşteri kaçar.
>
> 🤖 **Pito:** Hesap benim işim Hasan Amca! Ben bir bilgisayarım! 💪
>
> 👴 **Hasan Amca:** Peki 7 ekmeği 3 kişiye eşit paylaştır bakalım.
>
> 🤖 **Pito:** 2.3333333333... ekmek! 🤓
>
> 👴 **Hasan Amca:** Ekmeği keserek mi vereceğiz? 🙄 Herkese 2 tane, 1 tane de artar.

Pito o gün bölmenin birden fazla çeşidi olduğunu öğrendi.

---

## 🧮 Bölüm 1: Bakkal Hesabı (Aritmetik Operatörler)

| İşaret | Anlamı | Bakkal örneği | Sonuç |
|---|---|---|---|
| `+` | Topla | `15 + 10` (çay + simit) | `25` |
| `-` | Çıkar | `100 - 25` (para üstü) | `75` |
| `*` | Çarp | `6 * 15` (6 çay) | `90` |
| `/` | Böl (tam sonuç) | `7 / 3` | `2.333...` |
| `//` | **Tam** böl (kaç tane düşer?) | `7 // 3` (kişi başı ekmek) | `2` |
| `%` | **Kalan** (kaç tane artar?) | `7 % 3` (artan ekmek) | `1` |
| `**` | Üs al | `2 ** 3` | `8` |

> 🤖 **Pito diyor ki:** `//` ve `%` ikilisi **çok** işe yarar. Mesela 150 dakikayı saate çevirmek:
> ```python
> 150 // 60   # 2 saat
> 150 % 60    # 30 dakika
> ```
> Bir de `%` ile tek-çift kontrolü yapılır: `sayi % 2` sonucu 0 ise sayı çifttir.

**İşlem sırası** matematikteki gibidir: önce `**`, sonra `* / // %`, sonra `+ -`. Emin değilsen **parantez** kullan:

```python
2 + 3 * 4      # 14
(2 + 3) * 4    # 20
```

### Kısa Yollar

```python
kasa = 100
kasa += 25     # kasa = kasa + 25   → 125  (satış yaptık)
kasa -= 40     # kasa = kasa - 40   → 85   (toptancıya ödedik)
kasa *= 2      # kasa = kasa * 2    → 170
```

---

## ⚖️ Bölüm 2: Karşılaştırma ve Mantık

Pito'nun cevabı sadece **`True` (doğru)** veya **`False` (yanlış)** olabilir.

```python
fiyat = 45
fiyat > 30      # True   → büyük mü?
fiyat == 45     # True   → EŞİT Mİ? (iki tane = !)
fiyat != 50     # True   → eşit DEĞİL mi?
fiyat <= 40     # False
```

> 🪤 **Pito'nun Tuzağı:** `=` ile `==` çok karışır!
> - `fiyat = 45` → "fiyat kolisine 45 koy" (atama)
> - `fiyat == 45` → "fiyat 45 mi?" (soru)

### Mantık Kelimeleri: `and`, `or`, `not`

Hasan Amca'nın veresiye kuralı: *"Mahalleden olacak **VE** borcu 500'ü geçmeyecek."*

```python
mahalleli = True
borc = 300
veresiye_olur_mu = mahalleli and borc <= 500   # True
```

| Kelime | Anlamı | Ne zaman True? |
|---|---|---|
| `and` | VE | İkisi **de** doğruysa |
| `or` | VEYA | En az **biri** doğruysa |
| `not` | DEĞİL | Tersini alır |

```python
"simit" in "simit, poğaça, açma"   # True  → içinde geçiyor mu?
```

---

## 📿 Bölüm 3: Metinler, Harf Boncukları

Bir metin (string), ipe dizilmiş harf boncuklarıdır:

```
  metin = "SİMİT"

  boncuk:   S    İ    M    İ    T
  sıra  :   0    1    2    3    4     ← baştan sayınca
  sıra  :  -5   -4   -3   -2   -1     ← sondan sayınca
```

> 🤖 **Pito diyor ki:** Neden 0'dan başlıyor? Çünkü sıra numarası aslında *"baştan kaç adım ileride"* demek. İlk boncuk 0 adım ileride! Başta tuhaf gelir, 1 haftada alışırsın, söz.

### Tek Boncuk Seçmek (İndeksleme)

```python
urun = "SİMİT"
urun[0]     # 'S'  → ilk boncuk
urun[-1]    # 'T'  → son boncuk
```

### İpin Bir Parçasını Kesmek (Dilimleme)

`[başlangıç:bitiş]`: başlangıç **dahil**, bitiş **hariç**.

```python
urun = "POĞAÇA"
urun[0:3]   # 'POĞ'   → 0, 1, 2 (3 hariç!)
urun[3:]    # 'AÇA'   → 3'ten sona kadar
urun[:2]    # 'PO'    → baştan 2'ye kadar
urun[::-1]  # 'AÇAĞOP' → ters çevir 🔄
```

> 🪤 **Pito'nun Tuzağı:** Boncukları değiştiremezsin! Metinler **mühürlüdür** (*immutable*).
> ```python
> urun[0] = "K"   # ❌ TypeError
> ```
> Değiştirmek istersen yeni bir ip dizersin: `urun = "K" + urun[1:]`

### Metinlere Sihirli Komutlar (Metotlar)

Her metnin yanına `.` koyup komut verebilirsin:

```python
etiket = "  taze simit  "

etiket.strip()              # "taze simit"     → kenar boşlukları sil
etiket.upper()              # "  TAZE SİMİT  " → BÜYÜK HARF
etiket.title()              # "  Taze Simit  " → Her Kelime Büyük
etiket.replace("taze", "bayat")   # 😬
"simit,poğaça,açma".split(",")    # ['simit', 'poğaça', 'açma'] → parçala
" + ".join(["çay", "simit"])      # "çay + simit"                → birleştir
etiket.count("i")           # kaç tane 'i' var?
len(etiket)                 # kaç boncuk var? (boşluklar dahil)
```

> 🪤 **Pito'nun Tuzağı:** `etiket.upper()` yazmak etiketi **değiştirmez!** Yeni bir büyük harfli metin üretir. Saklamak istersen: `etiket = etiket.upper()`

> 🤖 **Pito diyor ki:** Türkçede bir sürprizim var: `"ISPARTA".lower()` sana `"isparta"` verir, `"ısparta"` değil. Python İngilizce kurallarıyla büyüdü, Türkçe "I-ı" ayrımını bilmez. Gerekirse önce `.replace("I", "ı")` yap.

### Özel Karakterler

```python
print("Simit\nPoğaça")   # \n = alt satıra geç
print("Ad\tFiyat")       # \t = tab boşluğu
```

---

## 🎒 Çantana Koy

```python
+  -  *  /     // (kaç tane)   % (kaç artar)   ** (üs)
+= -= *=       # kısa yollar
== != > < >= <=                 # karşılaştırma → True/False
and  or  not  in                # mantık

s[0]  s[-1]  s[1:4]  s[::-1]    # boncuk seç / kes / ters çevir
s.strip() .upper() .lower() .title() .replace(a, b)
s.split(",")   ",".join(liste)   len(s)   s.count("a")   s.find("a")
```

## 🏋️ Sıra Sende

1. ⭐ Kullanıcının girdiği sayı tek mi çift mi? (`%` kullan)
2. ⭐ 1000 TL'yi 7 kişiye paylaştır: kişi başı kaç TL düşer, kaç TL artar?
3. ⭐ Kullanıcının girdiği kelimenin ilk ve son harfini yazdır.
4. ⭐⭐ Girilen kelime **palindrom** mu? (Tersten okununca aynı: `kek`, `kabak`)
5. ⭐⭐ `ayse.yilmaz@gmail.com` adresinden kullanıcı adını (`@` öncesi) ayır.
6. ⭐⭐⭐ Kullanıcıdan "ad soyad" al, baş harflerini büyük ve noktalı yaz: `ayşe yılmaz` → `A.Y.`

## 🛠️ Dünyanın Projesi: Bakkal Fiş Yazıcı

[`proje_bakkal_fisi.py`](proje_bakkal_fisi.py): Hasan Amca müşterinin aldıklarını tek satırda yazıyor (`2 simit, 3 çay, 1 ayran`), Pito parçalayıp hesaplıyor, para üstünü **banknot banknot** veriyor ve şık bir fiş basıyor.

---

**➡️ Sonraki Dünya:** [🚦 Yol Ayrımı](../03-kosullar/). Pito karar vermeyi öğreniyor.
