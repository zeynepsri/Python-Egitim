# 🎓 Dünya 19: Mezuniyet
### Final Projesi: Pito'nun Cüzdanı, Harcama Takip Uygulaması

> 🧠 **Akılda Kalsın:** Büyük programlar büyük yazılmaz. **Küçük, iyi parçalar** yazılır ve birbirine **temiz** bağlanır.

---

## 🎬 Son Sahne

Pito, ilk dünyada fişi takılan o tozlu robottan çok farklı artık.

```
      ___________
     |           |      Taşındım, bakkalda çalıştım, Kapalıçarşı'da kayboldum,
     |  O     O  |      spor salonunda terledim, döner kestim, uçak uçurdum,
     |     ^     |      dedektif oldum, postanede staj yaptım...
     '-----+-----'
      .----+----.       ...ve bütün maaşımı harcadım. :)
      |  P  Y   |
      '---------'
```

> 🤖 **Pito:** Ay sonu geldi ve param bitti. Neye harcadığımı bilmiyorum. Dönerciye mi? Kitaplara mı? Araç kiralamaya mı?
>
> 🤖 **Pito:** Dur bir dakika... Ben artık **bunu çözecek programı yazabilirim!** 💡

Bu dünyada yeni bir şey öğrenmiyoruz. Öğrendiğin **her şeyi birleştiriyoruz.** Gerçek bir yazılım ekibinin yapacağı gibi.

---

## 💰 Ne Yapıyor?

```bash
cd 19-final-projesi
python -m harcama_takip ornek-veri          # Deneme verisi ekle
python -m harcama_takip ekle 250 market "Haftalık alışveriş"
python -m harcama_takip listele --ay 2026-12
python -m harcama_takip rapor
python -m harcama_takip butce market 3000
python -m harcama_takip butce
```

```
📊 2026-12 Raporu | Toplam: 22,671.15 TL

  kira      █████████████░░░░░░░  15,000.00 TL  %66.2
  market    ██░░░░░░░░░░░░░░░░░░   2,771.15 TL  %12.2
  eğitim    ██░░░░░░░░░░░░░░░░░░   2,500.00 TL  %11.0
  fatura    █░░░░░░░░░░░░░░░░░░░   1,200.00 TL  % 5.3
  ulaşım    ░░░░░░░░░░░░░░░░░░░░     750.00 TL  % 3.3
  eğlence   ░░░░░░░░░░░░░░░░░░░░     450.00 TL  % 2.0

🎯 Bütçe durumu (2026-12)
  🟡 market    ██████████████████░░  2,771.15 / 3,000.00 TL  (kalan: 228.85)
```

| Komut | Açıklama |
|---|---|
| `ekle 250 market "açıklama"` | Harcama ekle (`--tarih 2026-12-01` ile geçmiş tarih) |
| `listele --ay 2026-12 --kategori market --min 100` | Filtreleyerek listele |
| `sil 3` | Harcama sil |
| `rapor --ay 2026-12` | Kategori dağılımı, en büyük harcamalar, aylık trend |
| `butce market 5000` | Aylık bütçe belirle |
| `butce` | Bütçe durumu (%80'i geçince 🟡 uyarı, aşınca 🔴) |
| `disa-aktar rapor.csv --ay 2026-12` | Excel'de açılabilen CSV |
| `--depo sqlite` | JSON yerine SQLite veritabanı kullan |
| `-v` | Ayrıntılı log |

Veriler varsayılan olarak `~/.harcama_takip/` klasöründe saklanır.

---

## 🏗️ Mimari: Bir Lokanta Gibi Katmanlar

Hatırlarsan [Dünya 16](../16-eszamanlilik/)'daki lokantada herkesin bir işi vardı. Garson yemek pişirmez, aşçı masaya gitmez. Bu proje de aynı şekilde **katmanlara** ayrılmış:

```
  🧑 Kullanıcı
     │
     ▼
 ┌────────────────────────┐
 │ cli.py      🧑‍🍳 GARSON  │  Siparişi alır, tabağı sunar. Hesap yapmaz!
 └──────────┬─────────────┘    (argparse, ekrana yazdırma)
            ▼
 ┌────────────────────────┐
 │ servis.py   👨‍🍳 AŞÇI    │  Asıl işi yapar: filtreler, toplar, bütçeyi kontrol eder.
 └──────────┬─────────────┘    Ekrandan da diskten de habersizdir.
            ▼
 ┌────────────────────────┐
 │ depo.py     🗄️ KİLER    │  Malzemeleri saklar ve getirir.
 └──────────┬─────────────┘    JSON mu? SQLite mi? Bellek mi? Aşçı umursamaz.
            ▼
 ┌────────────────────────┐
 │ modeller.py 🥕 MALZEME  │  Harcama (dataclass), Kategori (Enum)
 └────────────────────────┘
```

```
harcama_takip/
├── __init__.py     → Paketin vitrini
├── __main__.py     → `python -m harcama_takip` giriş kapısı
├── modeller.py     → 🥕 Harcama, Kategori
├── depo.py         → 🗄️ Depo (soyut), BellekDepo, JsonDepo, SqliteDepo
├── servis.py       → 👨‍🍳 HarcamaServisi
└── cli.py          → 🧑‍🍳 Komut satırı arayüzü
tests/
├── test_harcama_servis.py
└── test_harcama_depo.py
conftest.py         → Ortak test hazırlıkları (fixture'lar)
```

### 🤔 Neden Bu Kadar Uğraş? Tek Dosya Olmaz mıydı?

Olurdu. Ama şunları düşün:

- 🌐 **"Bunu web sitesi yapalım"** dendiğinde → sadece garsonu (`cli.py`) değiştirirsin, yerine bir web arayüzü koyarsın. Aşçı ve kiler **aynen kalır.**
- 🗄️ **"Veriler veritabanında dursun"** dendiğinde → kilere yeni bir raf (`SqliteDepo`) eklersin. Aşçı fark etmez bile. (Projede zaten var: `--depo sqlite`)
- 🧪 **Test yazarken** → gerçek dosyaya dokunmadan `BellekDepo` ile aşçıyı test edersin. Saniyeden kısa sürer.

Aşçının kilere değil, **"kiler sözleşmesine"** (`Depo` soyut sınıfı) bağlı olmasına **Dependency Inversion** denir. Profesyonel yazılımın temel taşlarından biri.

---

## 🗺️ Hangi Dünya Nerede?

| Dünya | Bu projede nerede? |
|---|---|
| 📦 01 Değişkenler, 🏪 02 Metinler | Her yerde 🙂 |
| 🚦 03 Koşullar (`match`) | `cli.py` → komutları yönlendirme |
| 🃏 06 Sözlük, `defaultdict` | `servis.py` → kategori ve aylık toplamlar |
| 🍳 07 Fonksiyonlar | Her katman küçük, tek işlik fonksiyonlar |
| ✈️ 08 Hata yönetimi | Geçersiz tutar/kategori → `ValueError` → kullanıcıya kibar mesaj |
| 📔 09 Dosyalar (JSON, CSV) | `JsonDepo`, `csv_aktar`, bütçe dosyası |
| 🧰 10 Paketler | `harcama_takip` paketi, `from .depo import ...` |
| ⚔️ 11 & 🚗 12 OOP | Soyut `Depo`, kalıtım (`JsonDepo(BellekDepo)`), `@property`, `@classmethod`, `__post_init__`, `Enum` |
| 🥙 13 Generator | `Depo.tumu()` → kayıtları `yield` ile tek tek verir |
| 👨‍🍳 15 Type hints + pytest | Tüm kod tipli; fixture, parametrize, `tmp_path`, `caplog`, `capsys` |
| 🔍 17 Logging + argparse | Alt komutlar, `-v`, bütçe uyarıları |
| 🆕 **sqlite3** | `SqliteDepo` → gerçek bir veritabanı tablosu, `?` ile güvenli sorgular |

> 🪤 **Pito'nun Son Tuzağı: SQL Injection.** Veritabanı sorgusuna kullanıcı girdisini **asla** f-string ile koyma:
> ```python
> f"DELETE FROM harcamalar WHERE id = {kullanici_girdisi}"     # ❌ "1 OR 1=1" yazarsa HER ŞEY SİLİNİR
> "DELETE FROM harcamalar WHERE id = ?", (kullanici_girdisi,)  # ✅ Güvenli
> ```

---

## 🧪 Testler

```bash
pytest -v
```

`test_harcama_depo.py`'deki testler **parametrize edilmiş bir fixture** sayesinde **üç kiler türü için de** (bellek, JSON, SQLite) otomatik çalışır. Yani "hepsi aynı sözleşmeye uyuyor mu?" sorusunu tek seferde cevaplar.

---

## 🚀 Pito'dan Son Görevler: Projeyi Portfolyona Taşı

Bu proje, GitHub profilinde gösterebileceğin gerçek bir proje. Geliştirmek için fikirler:

1. ⭐ **Gelir** kaydı ekle, aylık net bakiyeyi göster.
2. ⭐ **Tekrarlayan harcamalar** (kira, abonelik) her ay otomatik eklensin.
3. ⭐⭐ Tutarları `float` yerine `decimal.Decimal` ile tut. Paranın kuruşu kaybolmasın (`0.1 + 0.2` tuzağını hatırla!).
4. ⭐⭐ `matplotlib` ile kategori pasta grafiği ve aylık çizgi grafiği çiz.
5. ⭐⭐ Döviz cinsinden harcama ekle, kuru [Dünya 18](../18-web-api/)'deki gibi bir API'den çek.
6. ⭐⭐⭐ **FastAPI** ile bir REST API yaz (`GET /harcamalar`, `POST /harcamalar`). Servis katmanını **hiç değiştirmeden** kullan!
7. ⭐⭐⭐ **Streamlit** ile tarayıcıda çalışan bir arayüz yap.
8. ⭐⭐⭐ **GitHub Actions** ile her `push`'ta testleri otomatik çalıştır, README'ye yeşil rozet ekle. ✅

---

```
        _______
       /_______\__      TEBRİKLER!
      ___________ \
     |  ^     ^  |      20 dünyayı geçtin.
     |   \___/   |      Artık sen de bir Python'cusun.
     '-----+-----'
      .----+----.       Bir sonraki dünyayı sen yaz.
    --|  P  Y   |--
      '-+-----+-'
        |     |
```

<div align="center">

**Pito'dan son söz:** *Kod yazmak bir kere öğrenilip biten bir şey değil. Her gün biraz yaz. Takıldığında hata mesajını oku, alttan yukarı. Ve en önemlisi: bozmaktan korkma.* 🤖💙

**[⬅️ Haritaya dön](../README.md)**

</div>
