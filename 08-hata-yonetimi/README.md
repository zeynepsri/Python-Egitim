# ✈️ Dünya 08: Kokpit
### Hata Yönetimi: try / except / else / finally / raise

> 🧠 **Akılda Kalsın:** `try` = **uçmayı dene.** `except` = **acil durum prosedürü.** İyi pilot motor durunca panik yapmaz, prosedürü uygular.

---

## 🎬 Sahne

Pito pilot olmak istiyor. Simülatörde ilk uçuşu:

> 🤖 **Pito:** Kalkış! Yükseliyorum! Harika gidiyor...
>
> 🚨 *BİP BİP BİP... SOL MOTOR ARIZASI*
>
> 🤖 **Pito:** ...
>
> 💥 *SİMÜLASYON SONA ERDİ*
>
> 👨‍✈️ **Kaptan Selin:** Pito, motor arızası olur. Kuş çarpar, yakıt azalır, hava bozar. Sorun **arızanın olması** değil, **ne yapacağını bilmemen.** Her pilotun bir **acil durum kitapçığı** vardır.

Şimdiye kadar yazdığın programlar Pito'nun ilk uçuşu gibiydi: bir şey ters gidince **çöküyordu.**

```python
yas = int(input("Yaşın: "))     # Kullanıcı "yirmi" yazarsa...
```
```
ValueError: invalid literal for int() with base 10: 'yirmi'
💥 Program çöktü.
```

---

## 🔍 Önce: Hata Mesajını Okumayı Öğren

Kırmızı yazılar korkutucu görünür ama aslında **yardım etmeye çalışırlar.** Alttan yukarı oku:

```
Traceback (most recent call last):
  File "ucus.py", line 3, in <module>       ← 2) NEREDE? 3. satırda
    yakit = int(girdi)
ValueError: invalid literal for int()...     ← 1) NE OLDU? (en önemli satır)
```

### En Sık Görülen Arızalar

| Arıza | Ne zaman? | Kokpit benzetmesi |
|---|---|---|
| `ValueError` | `int("yirmi")` | Yakıt göstergesine harf yazmak |
| `TypeError` | `"5" + 5` | Benzinle mazotu karıştırmak |
| `ZeroDivisionError` | `100 / 0` | 0 saatte 100 km gitmeye çalışmak |
| `IndexError` | `[1, 2][9]` | 9. koltuk yokken 9. koltuğa oturmak |
| `KeyError` | `{"a": 1}["b"]` | Olmayan kapı koduyla kapıyı açmak |
| `FileNotFoundError` | Olmayan dosyayı açmak | Uçuş planı çantada yok |
| `NameError` | Tanımlanmamış değişken | Hiç tanışmadığın birini anons etmek |

---

## 🛡️ `try` / `except`: Acil Durum Prosedürü

```python
try:
    yakit = int(input("Yakıt miktarı (litre): "))
    menzil = 10000 / yakit
    print(f"Menzil: {menzil} km")
except ValueError:
    print("⚠️ Yakıt sayıyla girilmeli!")
except ZeroDivisionError:
    print("⚠️ Yakıt sıfır! Kalkış iptal.")
```

Okunuşu: **"Şunları dene. ValueError olursa şu prosedürü, ZeroDivisionError olursa bu prosedürü uygula."**

- `try` bloğunda bir hata olursa Pito **hemen** o satırda durur ve uygun `except`'e atlar.
- Program **çökmez**, `except`'ten sonra yoluna devam eder.

Hata mesajını yakalamak istersen:

```python
except ValueError as hata:
    print(f"Arıza raporu: {hata}")
```

> 🪤 **Pito'nun Tuzağı: "Her şeyi yakala" kitapçığı**
> ```python
> try:
>     ...
> except:                 # ❌ Hangi arıza olursa olsun "sorun yok" de
>     print("Sorun yok")
> ```
> Bu, uyarı ışıklarının üstüne bant yapıştırmak gibidir. Motor yanıyor olabilir ama sen bilmezsin! **Sadece beklediğin hataları yakala.** Bilmediğin bir hata çıkarsa programın çöksün ki öğrenebilesin.

---

## ✅ `else` ve `finally`

```python
try:
    plan = open("ucus_plani.txt")
except FileNotFoundError:
    print("⚠️ Uçuş planı yok, manuel uçuyoruz")
else:
    print("✅ Plan bulundu, otomatik pilota veriliyor")   # Sadece hata YOKSA
    plan.close()
finally:
    print("🛬 İniş kontrol listesi tamamlandı")          # HER DURUMDA
```

| Blok | Ne zaman çalışır? | Kokpitte |
|---|---|---|
| `try` | Her zaman başlar | Uçuş |
| `except` | Hata **olursa** | Acil durum prosedürü |
| `else` | Hata **olmazsa** | Normal uçuş devam |
| `finally` | **Her durumda**, ne olursa olsun | İniş kontrol listesi |

`finally` genelde **temizlik** için kullanılır: dosyayı kapat, bağlantıyı kes, kilidi aç.

---

## 🚨 `raise`: Alarmı Sen Çal

Bazen Python bir şeyi hata saymaz ama **sen** sayarsın. Mesela yakıt negatif olamaz:

```python
def yakit_ayarla(litre):
    if litre < 0:
        raise ValueError("Yakıt negatif olamaz!")
    if litre > 5000:
        raise ValueError(f"Depo kapasitesi 5000 L, {litre} L sığmaz!")
    return litre
```

`raise` = **"Alarmı çal, bunu benden yukarıdaki biri halletsin."** Fonksiyonu çağıran kişi `try/except` ile yakalar.

> 🤖 **Pito diyor ki:** Sessizce yanlış çalışmak, gürültüyle çökmekten **çok daha tehlikelidir.** Yanlış bir veri görürsen sessizce `0` döndürme, alarm çal (`raise`)!

---

## 🏷️ Kendi Arıza Kodların

Büyük sistemlerde kendi hata türlerini tanımlarsın. Böylece hangi arızanın olduğu adından anlaşılır:

```python
class YakitYetersizHatasi(Exception):
    """Yakıt rotayı tamamlamaya yetmediğinde."""

class AgirlikAsimiHatasi(Exception):
    """Bagaj limiti aşıldığında."""

raise YakitYetersizHatasi("İstanbul-Tokyo için 3000 L daha lazım")
```

(`class`'ı [Dünya 11](../11-oop-temelleri/)'de detaylı öğreneceğiz, şimdilik bu kalıbı ezberle yeter.)

---

## 🤔 İki Pilot Felsefesi

| Felsefe | Yaklaşım | Kod |
|---|---|---|
| 🧐 **LBYL**: *Look Before You Leap* | "Atlamadan önce bak": önce kontrol et | `if "kapi" in kodlar: kodlar["kapi"]` |
| 🦅 **EAFP**: *Easier to Ask Forgiveness than Permission* | "İzin istemektense özür dilemek kolay": dene, olmazsa yakala | `try: kodlar["kapi"] except KeyError: ...` |

Python topluluğu genelde **EAFP**'yi sever. İkisi de doğru, duruma göre seç.

---

## 🎒 Çantana Koy

```python
try:
    riskli_is()
except ValueError as hata:      # beklediğin hatayı yakala
    ...
except (KeyError, IndexError):  # birden fazlası
    ...
else:                           # hata yoksa
    ...
finally:                        # her durumda (temizlik)
    ...

raise ValueError("mesaj")       # alarm çal
class BenimHatam(Exception): pass

❌ except:   → çıplak except kullanma
📖 Hata mesajını ALTTAN YUKARI oku
```

## 🏋️ Sıra Sende

1. ⭐ Kullanıcıdan iki sayı al, böl. Harf girilirse ve sıfıra bölünürse farklı mesajlar ver.
2. ⭐⭐ `guvenli_sayi_al(mesaj)` fonksiyonu yaz: kullanıcı geçerli bir tam sayı girene kadar sormaya devam etsin.
3. ⭐⭐ `liste_eleman_getir(liste, sira)`: geçersiz sırada `IndexError` yakalasın, `None` döndürsün.
4. ⭐⭐ `sifre_kontrol(sifre)`: 8 karakterden kısaysa `ValueError` fırlatsın, içinde rakam yoksa başka bir mesajla `ValueError` fırlatsın.
5. ⭐⭐⭐ Kendi `GecersizEpostaHatasi`'nı tanımla. `@` yoksa veya birden fazlaysa fırlat.

## 🛠️ Dünyanın Projesi: Pito Havayolları Check-in

[`proje_checkin.py`](proje_checkin.py): Yolcu adı, PNR kodu, bagaj ağırlığı, koltuk seçimi... Her adımda bir şey ters gidebilir! Kendi arıza kodlarımız (`BagajAsimiHatasi`, `KoltukDoluHatasi`...) ile her hatayı yakalayıp yolcuya düzgün bir mesaj veriyoruz. Sonunda da bir **biniş kartı** basıyoruz. 🎫

---

**➡️ Sonraki Dünya:** [📔 Gizli Günlük](../09-dosya-islemleri/). Pito'nun hafızası kalıcı oluyor.
