# 🔍 Dünya 17: Dedektif Pito
### Regex, Logging ve Komut Satırı Uygulamaları

> 🧠 **Akılda Kalsın:** Regex = **iz arayan büyüteç.** "Ali'yi bul" demezsin. "05 ile başlayan, 11 rakamlı her şeyi bul" dersin. Logging = **dedektifin not defteri.** argparse = **telsizden gelen emirler.**

---

## 🎬 Sahne

Gece yarısı. Karaköy'de, yağmurlu bir sokakta küçük bir büro. Kapıdaki camda yazıyor: **"PİTO · ÖZEL DEDEKTİF"** 🕵️

> 📞 **Müşteri:** Dedektif, elimde 3000 sayfalık bir yazışma dökümü var. İçinde bir yerlerde bir telefon numarası ve bir IBAN geçiyor. Bulabilir misiniz?
>
> 🤖 **Pito:** 3000 sayfa mı?! Ctrl+F ile ne arayacağım ki? Numarayı bilmiyorum ki!
>
> 🎩 **Emekli Dedektif Kemal Bey** *(köşedeki koltuktan)*: Numarayı bilmene gerek yok evlat. Numaranın **neye benzediğini** biliyorsun: 0 ile başlar, sonra 5 gelir, toplam 11 rakam. Sen **şekli** ara, **iz** ara.

---

# 🔎 Bölüm 1: Regex, İz Arayan Büyüteç

**Regex** (*regular expression*, düzenli ifade) = metin içinde **desen** aramak için minik bir dil.

```python
import re

metin = "Şüpheli 0532 123 45 67 numarasını aradı, sonra 0555 987 65 43'ü."
re.findall(r"05\d\d \d\d\d \d\d \d\d", metin)
# ['0532 123 45 67', '0555 987 65 43']  🎯
```

Dur, `\d` ne? Hemen anlatıyorum. 👇

### 🔤 İz Alfabesi

| İz | Anlamı | Örnek |
|---|---|---|
| `\d` | Bir **rakam** (digit) | `\d\d` → "42" |
| `\w` | Bir **harf, rakam veya _** (word) | `\w+` → "pito_42" |
| `\s` | Bir **boşluk** (space, tab, satır sonu) | |
| `.` | **Herhangi** bir karakter | `a.c` → "abc", "a7c" |
| `[abc]` | a, b **veya** c | `[aeıioöuü]` → sesli harf |
| `[0-9]` / `[a-z]` | Aralık | |
| `[^abc]` | a, b, c **dışında** herhangi biri | |
| `^` / `$` | Satır **başı** / **sonu** | `^Merhaba` |
| `\b` | Kelime sınırı | `\bkedi\b` → "kediler"i bulmaz |

### 🔢 Kaç Tane?

| İz | Anlamı |
|---|---|
| `*` | 0 veya daha fazla |
| `+` | 1 veya daha fazla |
| `?` | 0 veya 1 (opsiyonel) |
| `{3}` | Tam 3 tane |
| `{2,5}` | 2 ile 5 arası |

Şimdi telefon desenini daha akıllıca yazalım:

```python
r"05\d{2} \d{3} \d{2} \d{2}"
#  ──┬── ─┬─  ──┬─ ──┬─ ──┬─
#   05  2 rakam 3   2    2
```

Boşluk olsa da olmasa da bulsun:

```python
r"05\d{2}\s?\d{3}\s?\d{2}\s?\d{2}"     # \s? = "boşluk olabilir de olmayabilir de"
```

> 🪤 **Pito'nun Tuzağı:** Regex desenlerini her zaman **`r"..."`** (raw string) ile yaz. `r` olmazsa Python `\d`, `\b` gibi ters eğik çizgileri kendine göre yorumlamaya çalışır, desen bozulur. `"\b"` Python'da "geri silme" karakteridir! 😵

### 🧰 Dedektifin Araçları

```python
re.search(desen, metin)     # İlk izi bul → Match nesnesi ya da None
re.findall(desen, metin)    # BÜTÜN izleri bul → liste
re.fullmatch(desen, metin)  # Metnin TAMAMI desene uyuyor mu? (doğrulama için ⭐)
re.sub(desen, yeni, metin)  # İzleri değiştir (sansürle!)
re.split(desen, metin)      # İzlerden böl
```

```python
re.sub(r"\d{4} \d{4} \d{4} (\d{4})", r"**** **** **** \1", "Kart: 1234 5678 9012 3456")
# 'Kart: **** **** **** 3456'  🕶️
```

### 🎯 Gruplar: İzin Parçalarını Ayır

Parantez `( )` içine aldığın kısımları ayrıca yakalarsın. İsim de verebilirsin:

```python
m = re.search(r"(?P<gun>\d{2})\.(?P<ay>\d{2})\.(?P<yil>\d{4})", "Olay tarihi: 13.12.2026")
m.group("yil")       # '2026'
m.groupdict()        # {'gun': '13', 'ay': '12', 'yil': '2026'}
```

> 🤖 **Pito diyor ki:** Regex'i ezberlemeye çalışma. [regex101.com](https://regex101.com)'a git, deseni yaz, metni yapıştır. Her parçanın ne yaptığını renk renk gösterir. Profesyoneller de böyle yapıyor. 😉

> 🪤 **Pito'nun Tuzağı 2:** Regex güçlüdür ama her işe regex kullanma! "Metin 'Merhaba' ile mi başlıyor?" için `metin.startswith("Merhaba")` yeterli. *"Bir problemi regex ile çözmeye karar verdin. Artık iki problemin var."* (Eski bir programcı esprisi 😄)

---

# 📓 Bölüm 2: Logging, Dedektifin Not Defteri

Şimdiye kadar programın içinde ne olduğunu görmek için `print` kullandık. Ama gerçek bir dedektif notlarını **tarih, saat ve önem derecesiyle** yazar.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
)
log = logging.getLogger("dedektif")

log.debug("Şüphelinin ayakkabı numarası: 43")        # 🔬 Çok detay (INFO seviyesinde gizli)
log.info("Olay yerine varıldı")                      # ℹ️ Normal bilgi
log.warning("Kapı kilidi kurcalanmış")                # ⚠️ Dikkat
log.error("Kanıt dosyası bulunamadı")                 # ❌ Hata
log.critical("Şüpheli kaçtı!")                        # 🚨 Çok ciddi
```

```
2026-12-13 23:41:07 | INFO     | Olay yerine varıldı
2026-12-13 23:41:07 | WARNING  | Kapı kilidi kurcalanmış
...
```

### Neden print Değil?

| `print` | `logging` |
|---|---|
| Hep görünür | **Seviyeye göre** filtrelenir (DEBUG'ları sadece gerektiğinde aç) |
| Zaman yok | Otomatik **zaman damgası** |
| Sadece ekrana | Ekrana **ve/veya dosyaya** |
| Bitince hepsini silmen gerekir | Kodda kalır, sadece seviyeyi değiştirirsin |

```python
try:
    kanit = open("kanit.txt")
except FileNotFoundError:
    log.exception("Kanıt açılamadı")      # Hatanın tüm detayını (traceback) da yazar
```

> 🤖 **Pito diyor ki:** Logda değişkenleri f-string yerine `log.info("Şüpheli %s", isim)` şeklinde yazmak gelenektir. Böylece seviye kapalıysa metin hiç oluşturulmaz bile.

---

# 📻 Bölüm 3: argparse, Telsiz Emirleri

Şimdiye kadar programlarımız `input()` ile soru sordu. Ama profesyonel araçlar emirleri **baştan** alır:

```bash
python tarayici.py dosya.txt --tur telefon -v
```

```python
import argparse

parser = argparse.ArgumentParser(description="🔍 Delil tarayıcı")
parser.add_argument("dosya", help="Taranacak dosya")                      # Zorunlu
parser.add_argument("--tur", choices=["telefon", "eposta"], default="telefon")
parser.add_argument("-v", "--verbose", action="store_true", help="Detaylı log")
parser.add_argument("--limit", type=int, default=10)

args = parser.parse_args()
print(args.dosya, args.tur, args.verbose, args.limit)
```

Ve hediye olarak, `--help` **otomatik** oluşur:

```bash
$ python tarayici.py --help
usage: tarayici.py [-h] [--tur {telefon,eposta}] [-v] [--limit LIMIT] dosya

🔍 Delil tarayıcı

positional arguments:
  dosya                 Taranacak dosya
...
```

### Alt Komutlar (`git commit`, `git push` gibi)

```python
alt = parser.add_subparsers(dest="komut", required=True)
alt.add_parser("tara").add_argument("dosya")
alt.add_parser("dogrula").add_argument("deger")
```

```bash
python tarayici.py tara dosya.txt
python tarayici.py dogrula 05321234567
```

### Çıkış Kodları

Program bittiğinde bir **çıkış kodu** döndürür: `0` = her şey yolunda, başka bir sayı = sorun var. Diğer programlar (ve otomasyon betikleri) buna bakarak karar verir.

```python
import sys
sys.exit(0 if hepsi_gecerli else 1)
```

---

## 🎒 Çantana Koy

```python
re.search / findall / fullmatch / sub / split       r"desen" !
\d \w \s .   [abc] [^abc] [a-z]   ^ $ \b   * + ? {n} {n,m}   ( ) (?P<ad>...)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)
log.debug / info / warning / error / critical / exception

p = argparse.ArgumentParser(description="...")
p.add_argument("zorunlu");  p.add_argument("--ops", type=int, default=1)
p.add_argument("-v", action="store_true");  p.add_argument("--x", choices=[...])
alt = p.add_subparsers(dest="komut")
args = p.parse_args();  sys.exit(kod)
```

## 🏋️ Sıra Sende

1. ⭐ Bir metindeki tüm sayıları bul ve topla.
2. ⭐ Bir metindeki tüm e-posta adreslerini bul.
3. ⭐⭐ Şifre doğrulama: en az 8 karakter, en az 1 büyük harf, 1 küçük harf, 1 rakam. (İpucu: "lookahead" `(?=.*\d)` diye araştır.)
4. ⭐⭐ Bir metindeki tarihleri `13.12.2026` formatından `2026-12-13` formatına çevir (`re.sub` + gruplar).
5. ⭐⭐ Logları hem ekrana (INFO ve üstü) hem `dedektif.log` dosyasına (DEBUG ve üstü) yazan bir yapı kur.
6. ⭐⭐⭐ `argparse` ile `python hesap.py 3 5 --islem carp` şeklinde çalışan bir hesap makinesi yaz.

## 🛠️ Dünyanın Projesi: Delil Tarayıcı 🕵️

- [`delil_tarayici.py`](delil_tarayici.py): Türkiye'ye özel izleri tanıyan bir komut satırı aracı. **Telefon** numaralarını, **e-postaları**, **IBAN**'ları (MOD-97 kontrolüyle), **TC kimlik** numaralarını (algoritma kontrolüyle) ve **URL**'leri doğrular. Bir dosyanın içindeki bütün delilleri tek komutla çıkarır.
- [`test_delil_tarayici.py`](test_delil_tarayici.py): Kemal Bey'in titiz testleri.

```bash
python delil_tarayici.py telefon "0532 123 45 67"
python delil_tarayici.py iban "TR33 0006 1005 1978 6457 8413 26"
python delil_tarayici.py tckn 10000000146
python delil_tarayici.py cikar yazisma.txt -v
echo "beni ali@ornek.com adresinden ara" | python delil_tarayici.py cikar -
python delil_tarayici.py --help
```

> ⚠️ Bu araç **eğitim amaçlıdır.** Gerçek kişilere ait kimlik, telefon veya banka bilgilerini izinsiz toplamak yasalara (KVKK) aykırıdır. Testlerde yalnızca örnek/test verileri kullanıyoruz.

---

**➡️ Sonraki Dünya:** [📮 Postane](../18-web-api/). Pito internetteki diğer programlarla mektuplaşmayı öğreniyor.
