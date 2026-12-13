# 📮 Dünya 18: Postane
### Web API'leri ile Çalışmak

> 🧠 **Akılda Kalsın:** API = **mektuplaşma.** Doğru adrese, doğru formatta bir mektup (istek) gönderirsin, karşı taraf da bir cevap mektubu (yanıt) yollar. Zarfın üstündeki damga (durum kodu) sana ne olduğunu anlatır.

---

## 🎬 Sahne

Pito, Sirkeci'deki tarihi Büyük Postane'de staj yapıyor. Müdür Nurten Hanım ona ilk dersi veriyor:

> 📮 **Nurten Hanım:** Pito, bilgisayarlar da birbirine mektup yazar biliyor musun? Hava durumunu merak eden bir uygulama, hava durumu servisine bir mektup yollar: *"Sayın Servis, İstanbul'da hava nasıl?"* Servis de cevap yazar: *"Sayın Uygulama, 12 derece, yağmurlu."*
>
> 🤖 **Pito:** Saniyede binlerce mektup mu? Postacılar yetişiyor mu? 😮
>
> 📮 **Nurten Hanım:** Saniyenin binde biri kadar sürüyor. Ve bütün bu mektuplaşmanın bir dili var: **HTTP.** Bir de mektupların ortak bir formatı var: **JSON.** Hatırladın mı? [Dünya 09](../09-dosya-islemleri/)'da görmüştün!

---

## ✉️ Bir Mektubun Anatomisi

```
  📨 İSTEK (Request)                       📬 YANIT (Response)
  ┌─────────────────────────────┐          ┌──────────────────────────────┐
  │ Ne istiyorum: GET           │          │ Damga: 200 OK ✅              │
  │ Adres: api.hava.com/tahmin  │   ───►   │ Başlıklar: Content-Type: json│
  │ Ekler: ?sehir=istanbul      │          │ İçerik: {"sicaklik": 12, ...}│
  │ Başlıklar: kimim, ne isterim│   ◄───   │                              │
  └─────────────────────────────┘          └──────────────────────────────┘
```

### 📝 Mektup Türleri (HTTP Metotları)

| Tür | Anlamı | Postane benzetmesi |
|---|---|---|
| `GET` | Bilgi **iste** | "Bana kataloğunuzu gönderir misiniz?" |
| `POST` | Yeni bir şey **oluştur** | "Sipariş formumu gönderiyorum." |
| `PUT` / `PATCH` | **Güncelle** (tamamen / kısmen) | "Adresim değişti, kaydı düzeltin." |
| `DELETE` | **Sil** | "Aboneliğimi iptal edin." |

### 🏷️ Zarftaki Damgalar (Durum Kodları)

| Kod | Anlamı | Postacının notu |
|---|---|---|
| `200` | OK | ✅ "Teslim edildi, işte cevap" |
| `201` | Created | 🆕 "Kaydınız oluşturuldu" |
| `400` | Bad Request | 📝 "Mektubunuz anlaşılmıyor, formu yanlış doldurmuşsunuz" |
| `401` | Unauthorized | 🪪 "Kimliğinizi göstermediniz" |
| `403` | Forbidden | 🚫 "Kimliğinizi gördük ama bu bilgi size yasak" |
| `404` | Not Found | 🏚️ "Bu adreste kimse yok" |
| `429` | Too Many Requests | 🥵 "Çok fazla mektup yolladınız, biraz bekleyin" |
| `500` | Server Error | 🔥 "Bizim postanede yangın çıktı, sizlik bir şey yok" |

> 🤖 **Pito diyor ki:** Kural kolay: **2xx = başarı, 4xx = senin hatan, 5xx = onların hatası.**

---

## 📨 İlk Mektubun: `requests`

```bash
pip install requests
```

```python
import requests

yanit = requests.get(
    "https://jsonplaceholder.typicode.com/users/1",
    timeout=10,                         # 10 sn içinde cevap gelmezse vazgeç
)
print(yanit.status_code)                # 200
kullanici = yanit.json()                # JSON → Python sözlüğü ✨
print(kullanici["name"])                # "Leanne Graham"
print(kullanici["address"]["city"])     # İç içe sözlük (Dünya 06!)
```

> 🪤 **Pito'nun Tuzağı:** `timeout` yazmazsan ve karşı taraf hiç cevap vermezse, programın **sonsuza kadar** bekler. Postanenin önünde yıllarca bekleyen bir mektup gibi. 💀 **Her zaman timeout yaz.**

### Adrese Ek Bilgi: `params`

```python
requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 1}, timeout=10)
# Gerçekte gidilen adres: .../posts?userId=1
```

`params` sözlüğünü kullan, adresi elle birleştirme. Türkçe karakterleri ve boşlukları senin yerine düzgün kodlar.

### Form Göndermek: POST

```python
yanit = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "Merhaba Postane", "body": "Pito'dan sevgiler", "userId": 1},
    timeout=10,
)
print(yanit.status_code)   # 201 🆕
```

### Damgayı Kontrol Et: `raise_for_status()`

```python
yanit = requests.get(adres, timeout=10)
yanit.raise_for_status()      # 4xx veya 5xx ise hata fırlatır, 2xx ise sessizce geçer
```

### Postanede Neler Ters Gidebilir?

```python
try:
    yanit = requests.get(adres, timeout=5)
    yanit.raise_for_status()
    veri = yanit.json()
except requests.exceptions.Timeout:
    print("⏰ Karşı taraf zamanında cevap vermedi")
except requests.exceptions.ConnectionError:
    print("📡 İnternet bağlantısı yok ya da adres yanlış")
except requests.exceptions.HTTPError as h:
    print(f"🏷️ Kötü damga: {h.response.status_code}")
```

([Dünya 08](../08-hata-yonetimi/)'deki kokpit dersleri burada hayat kurtarıyor! ✈️)

---

## 🪪 Kimlik Kartı: API Anahtarları

Çoğu servis "Sen kimsin?" diye sorar. Sana bir **API anahtarı** verir, her mektuba onu eklersin:

```python
headers = {"Authorization": f"Bearer {anahtar}"}
requests.get(adres, headers=headers, timeout=10)
```

> 🚨 **Pito'nun En Önemli Tuzağı:** API anahtarını **asla kodun içine yazma** ve **asla GitHub'a yükleme!** Bot'lar GitHub'ı sürekli tarar, yüklediğin anahtar **dakikalar içinde** çalınabilir. Anahtarı **ortam değişkeninden** oku:
> ```python
> import os
> anahtar = os.environ["HAVA_API_KEY"]
> ```
> Yerelde `.env` dosyası kullanabilirsin. Ama `.env`'i mutlaka `.gitignore`'a ekle!

---

## 🚚 Toplu Gönderim: Session

Aynı postaneye çok mektup yollayacaksan her seferinde yeni zarf alma, **abonelik** başlat:

```python
with requests.Session() as postane:
    postane.headers.update({"User-Agent": "pito-ile-python/1.0"})
    for no in range(1, 6):
        postane.get(f"https://jsonplaceholder.typicode.com/posts/{no}", timeout=10)
```

Bağlantıyı yeniden kullanır, daha hızlıdır.

---

## 🧪 Postaneye Gitmeden Test Etmek: Mock

Testlerde gerçek mektup göndermek **yavaş** (internet), **güvenilmez** (servis çökebilir) ve bazen **pahalıdır** (ücretli API'ler). Çözüm: **sahte postacı** (mock).

```python
from unittest.mock import Mock

sahte_yanit = Mock()
sahte_yanit.json.return_value = {"sicaklik": 12}    # "Cevap şu olsun"
sahte_postane = Mock()
sahte_postane.get.return_value = sahte_yanit

istemci = HavaIstemcisi(session=sahte_postane)       # Gerçek yerine sahteyi ver
assert istemci.sicaklik("İstanbul") == 12           # İnternetsiz test! 🎉
```

> 🤖 **Pito diyor ki:** Bunu mümkün kılan şey, istemcinin `session`'ı **dışarıdan alması.** Kodunu "bağımlılıkları dışarıdan alacak" şekilde yazarsan test etmek çok kolaylaşır. Buna **dependency injection** denir. Final projesinde de göreceksin.

---

## 🌍 Pratik İçin Ücretsiz Postaneler (Anahtar Gerekmez)

| Servis | Ne var? |
|---|---|
| [JSONPlaceholder](https://jsonplaceholder.typicode.com) | Sahte blog verisi, GET/POST denemeleri için ideal |
| [Open-Meteo](https://open-meteo.com) | Hava durumu (projemiz bunu kullanıyor) |
| [REST Countries](https://restcountries.com) | Ülke bilgileri |
| [PokéAPI](https://pokeapi.co) | Pokémon verileri |

---

## 🎒 Çantana Koy

```python
import requests
r = requests.get(url, params={...}, headers={...}, timeout=10)
r = requests.post(url, json={...}, timeout=10)
r.status_code    r.json()    r.headers    r.raise_for_status()

2xx ✅ başarı    4xx 📝 senin hatan    5xx 🔥 onların hatası

except requests.exceptions.Timeout / ConnectionError / HTTPError
with requests.Session() as s: ...
os.environ["API_KEY"]        # 🚨 anahtar ASLA kodda/GitHub'da olmaz
from unittest.mock import Mock   # internetsiz test
```

## 🏋️ Sıra Sende

1. ⭐ JSONPlaceholder'dan 1 numaralı kullanıcının bütün gönderilerini çek, başlıklarını numaralı yazdır.
2. ⭐ Var olmayan bir adrese (`/posts/99999`) istek at, 404'ü düzgün bir mesajla yakala.
3. ⭐⭐ REST Countries ile kullanıcının yazdığı ülkenin başkentini, nüfusunu ve bayrağını (emoji!) göster.
4. ⭐⭐ Çektiğin veriyi JSON dosyasına kaydet. Dosya 10 dakikadan yeniyse API yerine dosyadan oku (basit önbellek).
5. ⭐⭐⭐ API `429` döndürürse [Dünya 14](../14-decorator-ve-context-manager/)'teki `@tekrar_dene` ile artan beklemeyle tekrar dene.

## 🛠️ Dünyanın Projesi: Hava Durumu Postacısı ⛅

- [`hava_durumu.py`](hava_durumu.py): Open-Meteo'ya iki mektup yolluyor: önce *"Bu şehir nerede?"*, sonra *"Orada hava nasıl?"*. Anlık durum ve 16 güne kadar tahmini emojilerle gösteriyor. Komut satırından çalışıyor (argparse), hataları kibarca yönetiyor.
- [`test_hava_durumu.py`](test_hava_durumu.py): Sahte postacılarla (mock) **internetsiz** testler.

```bash
python hava_durumu.py İstanbul
python hava_durumu.py Trabzon --gun 3
python hava_durumu.py --demo          # İnternet yoksa örnek veriyle
pytest -v
```

---

**➡️ Sonraki Dünya:** [🎓 Mezuniyet](../19-final-projesi/). Her şeyi birleştirme zamanı! 🎉
