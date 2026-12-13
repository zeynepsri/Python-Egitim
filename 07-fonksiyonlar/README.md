# 🍳 Dünya 07: Pito'nun Mutfağı
### Fonksiyonlar

> 🧠 **Akılda Kalsın:** Fonksiyon = **tarif.** Bir kere yazarsın, istediğin kadar pişirirsin. Malzemeler = **parametreler**, ortaya çıkan tabak = **return**.

---

## 🎬 Sahne

Pito, Nermin Teyze'nin yanında mutfakta. Bugün 5 farklı arkadaşına menemen yapacak.

> 🤖 **Pito:** Tamam, 1. menemen: Domatesi doğra, biberi kavur, yumurtayı kır... 2. menemen: Domatesi doğra, biberi kavur, yumurtayı kır... 3. menemen: Domatesi...
>
> 👵 **Nermin Teyze:** Evladım dur! Ben sana her seferinde baştan mı anlatıyorum? Tarifi **bir kere** yazarız. Sonra sadece **"menemen yap, 3 yumurtalı olsun"** deriz.
>
> 🤖 **Pito:** ...Tarif! Bir tarif yazsam, her seferinde **sadece adını** söylesem? 🤯

---

## 📜 İlk Tarifini Yaz

```python
def menemen_yap():
    print("🍅 Domatesi doğra")
    print("🫑 Biberi kavur")
    print("🥚 Yumurtayı kır")
    print("🍳 Menemen hazır!")
```

- `def` → **"Bir tarif tanımlıyorum"** (*define*)
- `menemen_yap` → tarifin adı (değişken kurallarıyla aynı)
- `()` → malzeme girişi (şimdilik boş)
- `:` ve girinti → tarifin adımları

> 🪤 **Pito'nun Tuzağı:** Tarifi **yazmak**, yemeği **pişirmek** değildir! Yukarıdaki kodu çalıştırırsan ekranda **hiçbir şey çıkmaz.** Sadece tarif deftere yazıldı. Pişirmek için tarifi **çağırman** lazım:
> ```python
> menemen_yap()      # Şimdi pişiyor! 🍳
> menemen_yap()      # Bir tane daha!
> ```

---

## 🧂 Malzemeler: Parametreler

Herkes menemeni aynı sevmez. Tarife malzeme girişi ekleyelim:

```python
def menemen_yap(yumurta, sogan_olsun_mu):
    print(f"🥚 {yumurta} yumurta kırıldı")
    if sogan_olsun_mu:
        print("🧅 Soğan eklendi (tartışmalı ama olsun)")
    print("🍳 Afiyet olsun!")

menemen_yap(3, True)
menemen_yap(2, False)
```

- Tanımlarken parantezin içindekiler: **parametre** (malzeme yeri)
- Çağırırken verdiğin değerler: **argüman** (gerçek malzeme)

### Varsayılan Malzeme

"Bir şey söylemezsen 2 yumurta koyarım":

```python
def menemen_yap(yumurta=2, sogan_olsun_mu=False):
    ...

menemen_yap()                       # 2 yumurta, soğansız
menemen_yap(4)                      # 4 yumurta, soğansız
menemen_yap(sogan_olsun_mu=True)    # İsimle söyle: 2 yumurta, soğanlı 🧅
```

> 🤖 **Pito diyor ki:** Malzemeyi **ismiyle** söylemek (`sogan_olsun_mu=True`) kodu çok okunaklı yapar. `menemen_yap(3, True)` görünce "True ne?" diye düşünürsün, ismiyle yazınca anında anlarsın.

---

## 🍽️ Tabağı Teslim Et: `return`

Şimdiye kadar tarifler ekrana bir şeyler **yazdı**. Ama gerçek bir tarif bir **tabak** üretir, onu alıp başka yerde kullanırsın.

```python
def porsiyon_hesapla(kisi_sayisi):
    yumurta = kisi_sayisi * 2
    return yumurta               # Tabağı teslim et

lazim_olan = porsiyon_hesapla(5)  # Tabağı al, koliye koy
print(f"{lazim_olan} yumurta almalıyım")    # 10
```

```
  porsiyon_hesapla(5)  ─────►  [ 🍳 tarif çalışır ]  ─────►  10
       malzeme                                            tabak (return)
```

> 🪤 **Pito'nun Tuzağı: `print` ≠ `return`**
> - `print` → yemeğin **fotoğrafını çekip** duvara asar. Görürsün ama yiyemezsin.
> - `return` → **tabağı eline verir.** İstediğini yaparsın: yer, başkasına verirsin, üstüne bir şey eklersin.
> ```python
> def kotu_tarif(x):
>     print(x * 2)       # Sadece gösterdi
>
> sonuc = kotu_tarif(5)  # Ekranda 10 yazar ama...
> print(sonuc + 1)       # ❌ TypeError: sonuc = None! Tabak yok!
> ```
> Fonksiyon `return` etmezse otomatik olarak `None` döndürür.

`return`'e gelince tarif **orada biter**, alt satırlara geçmez:

```python
def tadina_bak(tuz):
    if tuz > 5:
        return "🤢 Çok tuzlu!"
    return "😋 Harika!"
```

### Birden Fazla Tabak

```python
def alisveris_listesi(kisi):
    return kisi * 2, kisi * 1, kisi * 0.5     # yumurta, domates, biber

yumurta, domates, biber = alisveris_listesi(4)
```

(Arka planda bir tuple döner. [Dünya 05](../05-listeler-ve-tuple/)'teki unpacking'i hatırla!)

---

## 🏠 Mutfağın Kuralı: Kapsam (Scope)

Tarifin **içinde** hazırladığın şeyler o mutfakta kalır:

```python
def sos_yap():
    gizli_baharat = "kimyon"    # Sadece bu tarifin içinde var
    return "sos hazır"

sos_yap()
print(gizli_baharat)    # ❌ NameError: tanımıyorum!
```

> 🤖 **Pito diyor ki:** Bu bir **özellik**, hata değil! Her tarifin kendi tezgâhı var, birbirinin malzemesini karıştırmıyorlar. Bir tarifin dışarıdan bir şey alması gerekiyorsa **parametre** ile alsın, dışarıya bir şey vermesi gerekiyorsa **return** ile versin. Temiz mutfak = temiz kod.

---

## 🧺 Sınırsız Malzeme: `*args` ve `**kwargs`

Kaç malzeme geleceğini bilmiyorsan:

```python
def salata_yap(*sebzeler):            # Hepsi bir tuple'da toplanır
    print(f"🥗 Salata: {', '.join(sebzeler)}")

salata_yap("marul", "domates")
salata_yap("roka", "nar", "ceviz", "peynir")

def siparis(**ozellikler):            # İsimli olanlar sözlükte toplanır
    for anahtar, deger in ozellikler.items():
        print(f"  {anahtar}: {deger}")

siparis(boy="büyük", buz=False, seker=2)
```

---

## ⚡ Tek Satırlık Tarif: `lambda`

Çok küçük, isme bile gerek olmayan tarifler için:

```python
iki_katina_cikar = lambda x: x * 2
iki_katina_cikar(5)     # 10
```

En çok **sıralama** yaparken kullanılır:

```python
yemekler = [("Menemen", 15), ("Mantı", 60), ("Pilav", 25)]   # (ad, dakika)
yemekler.sort(key=lambda yemek: yemek[1])    # Pişme süresine göre sırala
```

---

## 🪆 Kendi Kendini Çağıran Tarif (Özyineleme)

Matruşka bebek gibi: her bebeğin içinde daha küçük bir bebek, en küçüğünde dur.

```python
def faktoriyel(n):
    if n <= 1:                     # En küçük bebek: DUR!
        return 1
    return n * faktoriyel(n - 1)   # İçteki bebeği aç

faktoriyel(5)   # 5 * 4 * 3 * 2 * 1 = 120
```

> 🪤 **Pito'nun Tuzağı:** Durma koşulunu (`if n <= 1`) unutursan matruşka hiç bitmez → `RecursionError`.

---

## 📝 Tarife Açıklama Yaz: Docstring

```python
def porsiyon_hesapla(kisi_sayisi):
    """Kişi sayısına göre gereken yumurta adedini döndürür."""
    return kisi_sayisi * 2
```

Üç tırnaklı açıklama = tarifin kullanım kılavuzu. `help(porsiyon_hesapla)` yazınca görünür.

---

## 🎬 Sahne Arkası: `if __name__ == "__main__":`

Bundan sonraki projelerde bunu sık göreceksin:

```python
def main():
    ...

if __name__ == "__main__":
    main()
```

Anlamı: *"Bu dosya **doğrudan çalıştırılıyorsa** main'i çalıştır. Başka bir dosya sadece tariflerimi **ödünç alıyorsa** (import) çalıştırma."* Yani tarif defterini başkasına verirsen, defter kendi kendine yemek yapmaya başlamaz. 😄 ([Dünya 10](../10-moduller-ve-paketler/)'da detaylı)

---

## 🎒 Çantana Koy

```python
def tarif(a, b=10, *args, **kwargs):
    """Ne yaptığını anlat."""
    ...
    return sonuc

tarif(1)              # çağır (yoksa çalışmaz!)
tarif(1, b=5)         # isimle argüman
x, y = iki_sey_dondur()

print → gösterir       return → teslim eder
İçeride tanımlanan, içeride kalır (scope)
lambda x: x * 2       sort(key=lambda e: e[1])
Özyinelemede DURMA KOŞULU şart
```

## 🏋️ Sıra Sende

1. ⭐ `selamla(isim)` fonksiyonu yaz: `"Merhaba Ayşe! 👋"` **döndürsün**.
2. ⭐ `alan(en, boy)`: dikdörtgen alanını döndürsün. `boy` verilmezse kare kabul etsin.
3. ⭐⭐ `asal_mi(n)`: True/False döndürsün. Sonra 1-100 arası asalları yazdır.
4. ⭐⭐ `ortalama(*sayilar)`: kaç sayı verilirse verilsin ortalamasını döndürsün; hiç verilmezse `None`.
5. ⭐⭐ `palindrom_mu(metin)`: boşlukları ve büyük/küçük harfi yok saysın (`"Ey Edip Adanada pide ye"` → True)
6. ⭐⭐⭐ Fibonacci'nin n. elemanını hem döngüyle hem özyinelemeyle yaz. `n=35` için ikisini dene. Hangisi yavaş? Neden?

## 🛠️ Dünyanın Projesi: Mutfak Ölçü Çevirici

[`proje_mutfak_cevirici.py`](proje_mutfak_cevirici.py): "1 su bardağı un kaç gram?", "Bu tarif 4 kişilik, ben 7 kişiye yapacağım, malzemeler ne olur?", "180°C kaç Fahrenheit?" Her işi ayrı bir fonksiyon (tarif) yapıyor, ana menü sadece tarifleri çağırıyor.

---

**➡️ Sonraki Dünya:** [✈️ Kokpit](../08-hata-yonetimi/). Pito işler ters gittiğinde ne yapacağını öğreniyor.
