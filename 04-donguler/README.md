# 🏋️ Dünya 04: Spor Salonu
### Döngüler: for ve while

> 🧠 **Akılda Kalsın:** `for` = **"10 tekrar şınav"** (kaç kere olduğu belli). `while` = **"yorulana kadar koş"** (bir şart bozulana kadar).

---

## 🎬 Sahne

Pito spor salonuna yazıldı. Hocası Kaan, kocaman kollarıyla bir program uzatıyor.

> 💪 **Kaan Hoca:** 10 şınav çek.
>
> 🤖 **Pito:** Tamam! Şöyle yazayım:
> ```python
> print("Şınav 1")
> print("Şınav 2")
> print("Şınav 3")
> ... (7 satır daha)
> ```
> 💪 **Kaan Hoca:** Peki yarın 100 şınav dersem? 🤨
>
> 🤖 **Pito:** ...100 satır? 😰
>
> 💪 **Kaan Hoca:** Bilgisayarlar tekrardan **sıkılmaz** Pito. Ona sadece **"bunu 100 kere yap"** de.

---

## 🔢 `for`: Sayılı Tekrar

```python
for tekrar in range(1, 11):
    print(f"Şınav {tekrar} 💪")
```

Okunuşu: **"1'den 11'e kadar (11 hariç) her sayı için, şunu yap."**

- `tekrar` → Her turda değişen bir koli. 1. turda 1, 2. turda 2...
- `range(1, 11)` → 1, 2, 3, ..., 10 sayılarını üretir.
- İçerideki (girintili) satırlar her turda tekrar çalışır.

### `range()` Nasıl Çalışır?

```python
range(5)          # 0, 1, 2, 3, 4          (0'dan başlar, 5 hariç)
range(1, 6)       # 1, 2, 3, 4, 5
range(0, 20, 5)   # 0, 5, 10, 15           (5'er 5'er atla)
range(10, 0, -1)  # 10, 9, 8, ..., 1       (geri say)
```

> 🤖 **Pito diyor ki:** `range` da metinlerdeki dilimleme gibi **bitişi dahil etmez.** "10'a kadar" demek istiyorsan `range(1, 11)` yaz.

### Sayı Dışında Şeyleri de Gezebilirsin

`for` aslında **"sıradaki her şey için"** demektir:

```python
for harf in "PİTO":
    print(harf)          # P, İ, T, O

for hareket in ["şınav", "mekik", "squat"]:
    print(f"Şimdi: {hareket}")
```

### Toplama Kalıbı

Döngülerde en sık kullanılan kalıp: **boş bir koli hazırla, her turda üstüne ekle.**

```python
toplam_kalori = 0                     # 1. Boş koli
for dakika in range(1, 31):
    toplam_kalori += 10               # 2. Her turda ekle
print(toplam_kalori)                  # 3. Döngü bitince kullan → 300
```

---

## 🏃 `while`: Şart Bozulana Kadar

Bazen kaç tur atacağını **bilemezsin**. "Yorulana kadar koş" gibi.

```python
enerji = 100

while enerji > 20:
    print(f"🏃 Koşuyorum... Enerji: {enerji}")
    enerji -= 15

print("😮‍💨 Yoruldum, bitti!")
```

Okunuşu: **"Enerji 20'den büyük OLDUĞU SÜRECE, koş."** Her turdan önce şartı kontrol eder.

> 🪤 **Pito'nun Tuzağı: Sonsuz Koşu Bandı!** Şart hiçbir zaman bozulmazsa Pito sonsuza kadar koşar:
> ```python
> enerji = 100
> while enerji > 20:
>     print("Koşuyorum")      # enerji hiç azalmıyor! 😱
> ```
> Program donarsa panik yapma, **`Ctrl + C`** ile durdur. Ve döngünün içinde şartı **değiştiren** bir satır olduğundan emin ol.

### Kullanıcı "Dur" Diyene Kadar

`while` en çok burada kullanılır:

```python
while True:                     # Sonsuz döngü... ama bilerek!
    komut = input("Devam? (e/h): ")
    if komut == "h":
        break                   # Döngüden çık
    print("Bir set daha! 💪")
```

---

## ⏭️ `break` ve `continue`

| Komut | Spor salonunda | Anlamı |
|---|---|---|
| `break` | "Sakatlandım, antrenman bitti!" | Döngüden **tamamen** çık |
| `continue` | "Bu seti atla, sonrakine geç" | Bu turu **atla**, sonraki tura geç |

```python
for set_no in range(1, 8):
    if set_no == 3:
        continue          # 3. seti atla (su molası 💧)
    if set_no == 6:
        break             # 6'da bırak (kramp 😖)
    print(f"Set {set_no}")
# Set 1, Set 2, Set 4, Set 5
```

---

## 🔁 İç İçe Döngüler

Antrenman programı: 3 gün, her gün 4 set.

```python
for gun in range(1, 4):
    print(f"📅 Gün {gun}")
    for set_no in range(1, 5):
        print(f"   Set {set_no}")
```

İçerideki döngü, dışarıdaki her tur için **baştan sona** çalışır. Toplam 3 × 4 = 12 set.

---

## 🏷️ Sayaçlı Gezme: `enumerate` ve `zip`

```python
hareketler = ["şınav", "mekik", "squat"]

# Sıra numarasıyla birlikte
for no, hareket in enumerate(hareketler, start=1):
    print(f"{no}. {hareket}")

# İki listeyi yan yana gezme
tekrarlar = [20, 30, 15]
for hareket, adet in zip(hareketler, tekrarlar):
    print(f"{hareket}: {adet} tekrar")
```

---

## 🤔 Hangisini Seçeyim?

```
Kaç tur atacağımı biliyor muyum?
 │
 ├─ EVET (10 şınav, listedeki her eleman) ──► for
 │
 └─ HAYIR (kullanıcı çıkana kadar, şifre doğru olana kadar) ──► while
```

---

## 🎒 Çantana Koy

```python
for i in range(10): ...          # 0..9
for i in range(1, 11): ...       # 1..10
for x in liste_ya_da_metin: ...
for no, x in enumerate(liste, start=1): ...
for a, b in zip(liste1, liste2): ...

while sart: ...                  # şartı değiştirmeyi UNUTMA
while True: ... break            # kullanıcı çıkana kadar

break      # döngüden çık
continue   # bu turu atla
Ctrl + C   # sonsuz döngüden kurtul 🆘
```

## 🏋️ Sıra Sende

1. ⭐ 1'den 100'e kadar sayıların toplamını bul.
2. ⭐ 7'nin çarpım tablosunu yazdır (`7 x 1 = 7` ...).
3. ⭐ 10'dan geriye sayıp sonunda "🚀 Kalkış!" yazdır.
4. ⭐⭐ Kullanıcı "q" yazana kadar sayı al, sonunda toplamı ve ortalamayı göster.
5. ⭐⭐ Girilen sayı **asal** mı? (1'e ve kendisine bölünür sadece)
6. ⭐⭐ Yıldızlarla piramit çiz:
   ```
       *
      ***
     *****
   ```
7. ⭐⭐⭐ FizzBuzz: 1'den 50'ye kadar yazdır; 3'e bölünenler yerine "Fizz", 5'e bölünenler yerine "Buzz", ikisine de bölünenler yerine "FizzBuzz". (Gerçek iş mülakatlarında sorulur! 😉)

## 🛠️ Dünyanın Projesi: Kaan Hoca'nın Tahmin Antrenmanı

[`proje_tahmin_antrenmani.py`](proje_tahmin_antrenmani.py): Kaan Hoca bugün 1 ile 100 arasında **kaç şınav çekeceğini** aklına tuttu. 7 hakkın var! Her tahminde "daha çok" ya da "daha az" diyor. Bildiğinde kaçıncı denemede bildiğine göre sana bir **unvan** veriyor.

---

**➡️ Sonraki Dünya:** [🎧 Çalma Listesi](../05-listeler-ve-tuple/). Pito bir sürü şeyi tek bir yerde tutmayı öğreniyor.
