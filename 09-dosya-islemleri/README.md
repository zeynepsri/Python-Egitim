# 📔 Dünya 09: Gizli Günlük
### Dosya İşlemleri: txt, csv, json

> 🧠 **Akılda Kalsın:** Program kapanınca **her şeyi unutur.** Dosya **unutmaz.** Hatırlamak istediğin her şeyi bir deftere yaz.

---

## 🎬 Sahne

Pito harika bir gün geçirdi. Gece programını kapatıp yattı. Sabah uyandı:

> 🤖 **Pito:** Dün çok güzel bir şey olmuştu... Neydi? Kimle tanışmıştım? Ne yemiştim? 😶
>
> 🤖 **Pito:** HİÇBİR ŞEY HATIRLAMIYORUM!

Şimdiye kadar yazdığımız bütün programların derdi buydu. Değişkenler (koliler) **RAM** denen kısa süreli hafızada yaşar. Program kapanınca hepsi **silinir.** Japon balığı gibi. 🐠

> 🤖 **Pito:** Çözüm basit: Bir **günlük** tutacağım. Defter kapansa bile içindekiler kalır.

```
  🧠 RAM (değişkenler)   →  hızlı ama unutkan   🐠
  💾 Disk (dosyalar)     →  yavaş ama kalıcı    🐘
```

---

## 📖 Defteri Aç, Yaz, Kapat

```python
defter = open("gunluk.txt", "w", encoding="utf-8")
defter.write("Bugün Python'da dosya yazmayı öğrendim!\n")
defter.close()
```

Üç adım: **aç → yaz → kapat.** Kapatmayı unutursan yazdıkların kaybolabilir.

### ✨ Daha İyi Yol: `with`

```python
with open("gunluk.txt", "w", encoding="utf-8") as defter:
    defter.write("Bugün Python'da dosya yazmayı öğrendim!\n")
# Burada defter OTOMATİK kapandı ✅
```

`with` = **"Bu blok bitince defteri kendin kapat."** Arada hata olsa bile kapatır. **Her zaman `with` kullan.**

> 🪤 **Pito'nun Tuzağı:** `encoding="utf-8"` yazmazsan Türkçe karakterler Windows'ta `GÃ¼naydÄ±n` gibi görünebilir. 😵 Her zaman ekle.

---

## ✏️ Defteri Hangi Niyetle Açıyorsun? (Modlar)

| Mod | Anlamı | Günlükte |
|---|---|---|
| `"r"` | **Read**: sadece oku | Eski günlükleri oku. (Defter yoksa hata!) |
| `"w"` | **Write**: sıfırdan yaz | ⚠️ **Defterin içini SİLER**, boş sayfadan başlar |
| `"a"` | **Append**: sona ekle | Bugünün notunu eskilerin **altına** ekle ⭐ |
| `"x"` | Yeni oluştur | Defter zaten varsa hata ver (kazara silmeyi önler) |

> 🪤 **Pito'nun Tuzağı (çok acı bir tuzak):** Günlüğe yeni bir şey eklemek için `"w"` kullanırsan **bütün eski anıların silinir!** 😱 Eklemek için `"a"` kullan.
> ```python
> with open("gunluk.txt", "w") as f:   # ❌ 3 yıllık günlük gitti
> with open("gunluk.txt", "a") as f:   # ✅ Sona eklendi
> ```

---

## 👀 Okumak

```python
# 1) Hepsini tek seferde
with open("gunluk.txt", encoding="utf-8") as defter:
    tum_icerik = defter.read()

# 2) Satır satır ⭐ (büyük dosyalar için en iyisi)
with open("gunluk.txt", encoding="utf-8") as defter:
    for satir in defter:
        print(satir.strip())     # strip: sondaki \n'i sil

# 3) Satırların listesi
with open("gunluk.txt", encoding="utf-8") as defter:
    satirlar = defter.readlines()
```

---

## 🗺️ Dosyanın Adresi: `pathlib`

Windows'ta yollar `C:\Users\pito\gunluk.txt`, Mac'te `/Users/pito/gunluk.txt`... Farklı! `pathlib` ikisinde de çalışır:

```python
from pathlib import Path

klasor = Path("gunlukler")
klasor.mkdir(exist_ok=True)          # Klasör oluştur (varsa sorun etme)
dosya = klasor / "2026-12.txt"       # Yolları / ile birleştir 🎉

dosya.write_text("Merhaba", encoding="utf-8")   # Kısa yoldan yaz
dosya.read_text(encoding="utf-8")               # Kısa yoldan oku
dosya.exists()                                  # Var mı?
dosya.name, dosya.suffix                        # "2026-12.txt", ".txt"

for f in klasor.glob("*.txt"):                  # Klasördeki tüm .txt'ler
    print(f)
```

---

## 📊 Tablo Gibi Veriler: CSV

Excel'de açılabilen, virgülle ayrılmış tablolar:

```
tarih,ruh_hali,uyku_saati
2026-12-11,😊,8
2026-12-12,😴,5
```

```python
import csv

# Yazmak
with open("uyku.csv", "w", newline="", encoding="utf-8") as f:
    yazici = csv.writer(f)
    yazici.writerow(["tarih", "ruh_hali", "uyku_saati"])
    yazici.writerow(["2026-12-11", "😊", 8])

# Okumak: her satır bir sözlük gelir ⭐
with open("uyku.csv", encoding="utf-8") as f:
    for satir in csv.DictReader(f):
        print(satir["tarih"], satir["uyku_saati"])
```

> 🪤 **Pito'nun Tuzağı:** CSV'den okunan **her şey metindir!** `satir["uyku_saati"]` → `"8"` (metin). Toplamadan önce `int()` ile çevir.

---

## 🧩 Python'un En Sevdiği Format: JSON

Sözlükleri ve listeleri **olduğu gibi** dosyaya kaydetmek için. İnternetteki verilerin çoğu (API'ler) JSON'dur.

```python
import json

gunluk = {
    "sahip": "Pito",
    "kayitlar": [
        {"tarih": "2026-12-12", "not": "Python öğrendim", "ruh_hali": "😊"},
    ],
}

# Sözlük → dosya
with open("gunluk.json", "w", encoding="utf-8") as f:
    json.dump(gunluk, f, ensure_ascii=False, indent=2)

# Dosya → sözlük
with open("gunluk.json", encoding="utf-8") as f:
    gunluk = json.load(f)

print(gunluk["kayitlar"][0]["not"])     # "Python öğrendim"
```

- `ensure_ascii=False` → Türkçe ve emoji düzgün görünsün (`\u00f6` olmasın)
- `indent=2` → Dosya güzel girintili, okunaklı olsun

> 🤖 **Pito diyor ki:** JSON'un dosyadaki hali neredeyse Python sözlüğüyle aynı. Tek farklar: `True` → `true`, `None` → `null`, tırnaklar hep çift `"`.

---

## 🎒 Çantana Koy

```python
with open("d.txt", "r"/"w"/"a", encoding="utf-8") as f:
    f.read()   f.readlines()   for satir in f:   f.write("...\n")

"w" = SİLER ve yazar     "a" = sona ekler     "r" = okur

from pathlib import Path
p = Path("klasor") / "dosya.txt"
p.exists()  p.read_text()  p.write_text()  p.mkdir(exist_ok=True)

csv.writer(f).writerow([...])        csv.DictReader(f)
json.dump(veri, f, ensure_ascii=False, indent=2)       json.load(f)
json.dumps(veri)  → metin            json.loads(metin) → veri
```

## 🏋️ Sıra Sende

1. ⭐ Kullanıcı "bitti" yazana kadar satır al, hepsini `notlar.txt`'ye kaydet. Programı tekrar çalıştırınca eskilerin silinmediğinden emin ol!
2. ⭐ Bir metin dosyasındaki satır ve kelime sayısını bul.
3. ⭐⭐ Program her açıldığında "Bu program X kez çalıştırıldı" desin (sayıyı bir dosyada tut).
4. ⭐⭐ Bir CSV'deki notların ortalamasını hesapla.
5. ⭐⭐⭐ Kişi listesini (ad, telefon) JSON'a kaydeden ve tekrar yükleyen mini rehber yaz. Dosya bozuksa (`json.JSONDecodeError`) program çökmesin.

## 🛠️ Dünyanın Projesi: Pito'nun Gizli Günlüğü

[`proje_gizli_gunluk.py`](proje_gizli_gunluk.py): Her gün bir not ve ruh hali emojisi yaz, JSON'da sakla. Eski günleri oku, kelimeyle ara, **ruh hali istatistiği** gör (en çok 😊 mu 😴 mu?), günlüğünü güzel bir `.txt` kitapçığa dönüştür. Ve evet, bir **şifresi** de var. 🔐

---

**➡️ Sonraki Dünya:** [🧰 Alet Çantası](../10-moduller-ve-paketler/). Pito başkalarının yaptığı aletleri kullanmayı öğreniyor.
