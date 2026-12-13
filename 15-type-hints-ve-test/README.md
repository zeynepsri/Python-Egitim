# 👨‍🍳 Dünya 15: Jüri Masası
### Type Hints ve Test Yazma (pytest)

> 🧠 **Akılda Kalsın:** Yemeği **müşteriden önce jüri tadar.** Test = kodunu kullanıcıdan önce tadan jüri. Type hint = tabağın üstündeki **içindekiler etiketi.**

---

## 🎬 Sahne

Pito bir yemek yarışmasına katıldı. İlk turda harika bir mercimek çorbası yaptı, tabağı jüriye uzattı.

> 👨‍🍳 **Jüri Şef Ömer:** *(bir kaşık alır)* ...Tuz koymamışsın.
>
> 🤖 **Pito:** Ama dün yaptığımda koymuştum! Bugün tarifi biraz değiştirdim, sadece kimyonu artırdım...
>
> 👨‍🍳 **Şef Ömer:** İşte mesele bu. **Bir şeyi değiştirdin, başka bir şey bozuldu, haberin olmadı.** Profesyonel mutfakta her tabak servis edilmeden önce **tadılır.** Her seferinde. İstisnasız.

Yazılımda bu tadımın adı **test.** Ve onu insan değil, bilgisayar yapar. Saniyede yüzlerce kez.

---

# 🏷️ Bölüm 1: Type Hints, İçindekiler Etiketi

Python sana "bu değişkenin tipi ne?" diye sormaz. Bu özgürlük güzel ama büyük projelerde başını ağrıtır:

```python
def indirim_uygula(fiyat, oran):
    return fiyat * (1 - oran)

indirim_uygula("100", 0.2)    # 💥 TypeError. Ama neden? Fonksiyon "100" alabilir mi, bilmiyordun ki!
```

Tabağın üstüne **etiket** yapıştıralım:

```python
def indirim_uygula(fiyat: float, oran: float) -> float:
    return fiyat * (1 - oran)
```

- `fiyat: float` → "fiyat ondalıklı sayı olmalı"
- `-> float` → "bu fonksiyon ondalıklı sayı döndürür"

Değişkenlere de etiket yapıştırabilirsin:

```python
yas: int = 25
menu: list[str] = ["çorba", "pilav"]
stok: dict[str, int] = {"un": 10}
koordinat: tuple[float, float] = (41.0, 29.0)
indirim: float | None = None          # float VEYA None olabilir
```

> 🪤 **Pito'nun Tuzağı:** Etiket **sadece etikettir!** Python çalışırken kontrol etmez:
> ```python
> indirim_uygula("100", "yarı")   # Etikete rağmen Python çalıştırmayı DENER (ve çöker)
> ```
> Peki ne işe yarıyor?
> 1. **Editörün** (VS Code, PyCharm) seni anında uyarır, kırmızı dalgalı çizgi çeker 〰️
> 2. **mypy** aracı kodu çalıştırmadan tüm etiketleri kontrol eder
> 3. Kodu okuyan **insan** (3 ay sonraki sen dahil) ne beklendiğini hemen anlar

```bash
pip install mypy
mypy dosyam.py           # Etiket uyuşmazlıklarını bulur
```

### Sık Kullanılanlar

```python
from collections.abc import Callable, Iterator

def bul(kod: str) -> dict | None: ...                     # Bulamazsa None
def uygula(f: Callable[[int], int], x: int) -> int: ...   # Fonksiyon alan fonksiyon
def say(n: int) -> Iterator[int]: ...                     # Generator
```

---

# 🧪 Bölüm 2: Test, Jürinin Tadımı

## En Basit Tadım: `assert`

```python
def kdv_ekle(fiyat):
    return fiyat * 1.20

assert kdv_ekle(100) == 120     # Sessiz = geçti ✅
assert kdv_ekle(0) == 0
assert kdv_ekle(50) == 70       # ❌ AssertionError!
```

`assert` = **"Bu doğru olmalı. Değilse bağır."**

## Profesyonel Jüri: pytest

```bash
pip install pytest
```

Kurallar çok basit:
1. Test dosyasının adı `test_` ile başlar: `test_mutfak.py`
2. Test fonksiyonlarının adı `test_` ile başlar: `def test_kdv():`
3. İçinde `assert` kullanırsın

```python
# test_mutfak.py
from mutfak import kdv_ekle

def test_kdv_100_icin_120():
    assert kdv_ekle(100) == 120

def test_sifir_fiyat():
    assert kdv_ekle(0) == 0
```

```bash
pytest -v
```
```
test_mutfak.py::test_kdv_100_icin_120  PASSED  ✅
test_mutfak.py::test_sifir_fiyat       PASSED  ✅
```

Bir şey bozulursa pytest sana **tam olarak ne beklediğini ve ne bulduğunu** gösterir:

```
>       assert kdv_ekle(100) == 120
E       assert 118.0 == 120
```

## Hata Vermesi Gereken Durumları Tatmak

Bazen doğru davranış **hata vermektir.** Negatif fiyat kabul edilmemeli:

```python
import pytest

def test_negatif_fiyat_kabul_edilmez():
    with pytest.raises(ValueError):
        kdv_ekle(-50)
```

## Fixture: Tezgâhı Hazırlamak

Her testten önce aynı hazırlığı yapıyorsan (malzemeleri tezgâha dizmek gibi):

```python
@pytest.fixture
def dolu_buzdolabi():
    return Buzdolabi(["yumurta", "domates", "biber"])

def test_menemen_yapilabilir(dolu_buzdolabi):         # Parametre adıyla gelir!
    assert dolu_buzdolabi.yapilabilir_mi("menemen")

def test_mantı_yapilamaz(dolu_buzdolabi):
    assert not dolu_buzdolabi.yapilabilir_mi("mantı")
```

Her test **tertemiz, yeni bir** buzdolabı alır. Testler birbirini etkilemez.

> 🤖 **Pito diyor ki:** `tmp_path` hazır bir fixture'dır: her teste boş, geçici bir klasör verir. Dosya yazan kodları test ederken bilgisayarını kirletmezsin.

## Parametrize: Aynı Tadımı 10 Tabakla

```python
@pytest.mark.parametrize("fiyat, beklenen", [
    (100, 120),
    (0, 0),
    (50, 60),
    (9.99, 11.988),
])
def test_kdv(fiyat, beklenen):
    assert kdv_ekle(fiyat) == pytest.approx(beklenen)   # Ondalıklarda approx kullan
```

Tek test fonksiyonu → 4 ayrı test.

> 🪤 **Pito'nun Tuzağı:** Ondalıklı sayıları `==` ile karşılaştırma! `0.1 + 0.2 == 0.3` → **False** 😱 (bilgisayarlar ondalığı tam saklayamaz). `pytest.approx()` kullan.

---

## 👨‍🍳 Şef Ömer'in Test Kuralları

1. **Her test tek bir şeyi tatsın.** "Çorba hem tuzlu hem sıcak hem kıvamlı" diye tek test yazma.
2. **Test adı ne test ettiğini anlatsın:** `test_bos_baslik_hata_verir` > `test_3`
3. **AAA düzeni:**
   ```python
   def test_gorev_tamamlama():
       liste = GorevListesi()          # Arrange (hazırla)
       liste.ekle("Çorba yap")
       liste.tamamla(1)                # Act (yap)
       assert liste.getir(1).tamamlandi   # Assert (doğrula)
   ```
4. **Sınırları tat:** Boş liste, sıfır, negatif sayı, çok uzun metin, Türkçe karakter...
5. **Bir hata bulunca önce onu yakalayan testi yaz,** sonra düzelt. Böylece o hata bir daha asla geri gelemez.

---

## 🎒 Çantana Koy

```python
def f(a: int, b: str = "x") -> list[str]: ...
x: dict[str, int] = {}       y: float | None = None
mypy dosya.py

# test_xxx.py
import pytest
def test_bir_sey():
    assert sonuc == beklenen

with pytest.raises(ValueError): ...
@pytest.fixture  def hazirlik(): return ...
@pytest.mark.parametrize("a, b", [(1, 2), (3, 4)])
pytest.approx(0.3)           tmp_path   capsys   caplog
```
```bash
pytest       pytest -v       pytest -k "kdv"       pytest -x  (ilk hatada dur)
```

## 🏋️ Sıra Sende

1. ⭐ [Dünya 07](../07-fonksiyonlar/)'deki `palindrom_mu`'ya tip ipuçları ekle, 5 test yaz.
2. ⭐ `asal_mi(n)` için `parametrize` ile 10 değer test et (0, 1, 2 ve negatif sayıları unutma!).
3. ⭐⭐ [Dünya 11](../11-oop-temelleri/)'deki `Kahraman` sınıfı için test yaz: can 0'ın altına düşmemeli, 100'ü geçmemeli.
4. ⭐⭐ [Dünya 12](../12-oop-ileri/)'deki araç kiralamada kilometrenin geri sarılamadığını test et.
5. ⭐⭐⭐ Önce test yaz, sonra kodu! (Buna **TDD** denir.) `sifre_guclu_mu(sifre)` fonksiyonu için 8 test yaz, hepsi kırmızı olsun. Sonra fonksiyonu yaz, hepsi yeşile dönsün. 🟥➡️🟩

## 🛠️ Dünyanın Projesi: Jürili Görev Listesi

- [`gorev_listesi.py`](gorev_listesi.py): Tip ipuçlarıyla yazılmış, JSON'a kaydeden bir görev yöneticisi (öncelik, son tarih, etiket, gecikme kontrolü, ilerleme yüzdesi)
- [`test_gorev_listesi.py`](test_gorev_listesi.py): Şef Ömer'in **23 tadımı:** fixture'lar, parametrize, `pytest.raises`, `tmp_path` ile kayıt testi

```bash
pytest -v                    # Jüri tadıyor 👨‍🍳
python gorev_listesi.py      # Demo
```

> 🤖 **Pito diyor ki:** Testleri çalıştır. Sonra `gorev_listesi.py`'de bilerek bir şeyi boz (mesela `ilerleme()`'de `* 100`'ü sil) ve testleri tekrar çalıştır. Jürinin seni anında yakaladığını göreceksin. İşte o an testlerin değerini anlarsın. 😄

---

**➡️ Sonraki Dünya:** [🍽️ Yoğun Lokanta](../16-eszamanlilik/). Pito aynı anda birden fazla iş yapmayı öğreniyor.
