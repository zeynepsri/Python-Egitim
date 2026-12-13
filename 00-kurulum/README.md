# 🔌 Dünya 00: Pito Uyanıyor
### Kurulum ve İlk Program

> 🧠 **Akılda Kalsın:** Bilgisayar **çok hızlı** ama **çok saf** bir yardımcıdır. Ne dersen harfi harfine yapar, ne demek istediğini asla tahmin etmez.

---

## 🎬 Sahne

Bir depoda, tozlu bir kutunun içinde küçük bir robot duruyor. Fişini takıyorsun.

```
   *bzzzt*  ...  *bip*
    .-----------.
    |  O     O  |
    |     ^     |
    '-----------'
```

> 🤖 **Pito:** Merhaba! Ben Pito. Aaa, sen de yenisin değil mi? Hiç sorun değil. Ben de yeni uyandım ve hiçbir şey bilmiyorum.
>
> Benim bir özelliğim var: **Söylediğin her şeyi yaparım. Ama sadece söylediğini.** "Bana çay getir" dersen, bardağa koymadan avucuma doldurup getirebilirim. 😅 O yüzden bana çok net konuşman lazım.
>
> Benimle konuşmanın dili de **Python**.

---

## 🐍 Python da Ne?

Bilgisayarlar aslında sadece `0` ve `1` anlar. Sen `01101000 01101001` yazmak istemezsin, değil mi?

**Python, insanla bilgisayar arasındaki tercümandır.** Sen İngilizceye benzeyen bir dille yazarsın, Python bunu bilgisayarın anlayacağı dile çevirir.

```python
print("Merhaba")
```

Bu satırı okuyunca bile ne yaptığını tahmin edebiliyorsun, değil mi? Python'u popüler yapan şey tam olarak bu: **okunabilirlik**.

Python'la neler yapılır?
- 🤖 Yapay zekâ ve makine öğrenmesi (sohbet robotları, yüz tanıma, sürücüsüz araçlar)
- 🌐 Web siteleri (Instagram'ın arka tarafında Python var)
- 📊 Veri analizi
- 🔁 Sıkıcı işleri otomatikleştirme (1000 dosyanın adını 1 saniyede değiştirmek gibi)
- 🎮 Oyunlar, robotlar, drone'lar...

---

## 🔧 Pito'yu Bilgisayarına Kuralım

### 🪟 Windows

1. [python.org/downloads](https://www.python.org/downloads/) adresine git, sarı **Download Python** butonuna bas.
2. İndirilen dosyayı aç.
3. 🚨 **EN ÖNEMLİ ADIM:** Alttaki **"Add python.exe to PATH"** kutucuğunu işaretle!
4. **Install Now**'a bas.

> 🪤 **Pito'nun Tuzağı:** O kutucuğu işaretlemeyi unutursan bilgisayar "Python mı? Tanımıyorum" der. Unuttuysan kurulumu tekrar çalıştır, **Modify** de ve kutucuğu işaretle.

### 🍎 macOS

[python.org](https://www.python.org/downloads/) adresinden macOS için olanı indirip kur. (Homebrew biliyorsan: `brew install python`)

### 🐧 Linux

Büyük ihtimalle zaten kurulu. Değilse: `sudo apt install python3 python3-pip python3-venv`

### ✅ Kuruldu mu?

**Terminal** aç (Windows'ta Başlat'a `cmd` yaz, Mac'te `Terminal` uygulaması) ve şunu yaz:

```bash
python --version
```

`Python 3.12.x` gibi bir şey görüyorsan **tebrikler, Pito uyandı!** 🎉

> 🤖 **Pito diyor ki:** Mac ve Linux'ta `python` yerine `python3` yazman gerekebilir. Bu kitap boyunca `python` yazdığım her yerde sende `python3` olabilir.

---

## ✍️ Kod Nereye Yazılır?

Bir **kod editörü** lazım. Word gibi düşün ama kod için.

| Editör | Kimin İçin? |
|---|---|
| **Thonny** | En sade olanı. "Bilgisayardan korkuyorum" diyenler için ideal. |
| **VS Code** + Python eklentisi | En popüler. Önerimiz bu. |
| **PyCharm Community** | Büyük projeler için güçlü bir seçenek. |

---

## 💬 Pito ile Konuşmanın 2 Yolu

### 1. Anlık sohbet (REPL)

Terminale `python` yaz, Enter'a bas. `>>>` işaretini göreceksin. Bu, Pito'nun "seni dinliyorum" deme şekli:

```python
>>> 2 + 3
5
>>> print("Merhaba Pito!")
Merhaba Pito!
>>> exit()
```

Hızlı denemeler için harika ama kapatınca yazdıkların **kaybolur**.

### 2. Mektup yazmak (dosya)

Uzun talimatları bir dosyaya yazarsın, Pito okur ve sırayla yapar. Dosya adı `.py` ile biter:

```bash
python merhaba.py
```

---

## 🗣️ İlk Talimat: `print()`

`print` = **"ekrana yaz"** demek.

```python
print("Merhaba Dünya!")
```

- `print` → ne yapılacağı (komut)
- `( )` → komuta verdiğin malzeme buraya girer
- `" "` → içindekinin **yazı** olduğunu söyler

> 🪤 **Pito'nun Tuzağı:** Tırnakları unutursan Pito şaşırır:
> ```python
> print(Merhaba)    # ❌ NameError: name 'Merhaba' is not defined
> ```
> Pito "Merhaba diye bir şey tanımıyorum" diyor. Çünkü tırnaksız kelimeleri **isim** sanıyor. Tırnak = "bu bir yazı, olduğu gibi al" demek.

---

## 💭 Yorum Satırları: Kendine Not

`#` işaretinden sonra yazdıklarını Pito **görmezden gelir**. Bunlar insanlar için notlardır.

```python
# Bu satırı Pito okumaz. Sana not.
print("Bunu okur")  # Satırın sonuna da not yazabilirsin
```

> 🤖 **Pito diyor ki:** 3 ay sonra kendi kodunu açtığında "bunu ben mi yazdım?" diyeceksin. Yorumlar gelecekteki sana mektuptur.

---

## 🎒 Çantana Koy

| Şey | Anlamı |
|---|---|
| `python --version` | Python kurulu mu? |
| `python dosya.py` | Dosyayı çalıştır |
| `print("...")` | Ekrana yaz |
| `"..."` | Bu bir metin |
| `# ...` | Yorum, çalışmaz |
| Kırmızı hata mesajı | Korkma, **en alttaki satırı** oku, sorun orada yazar |

## 🏋️ Sıra Sende

1. ⭐ Ekrana adını, yaşını ve yaşadığın şehri **3 ayrı satırda** yazdır.
2. ⭐ REPL'i aç ve `365 * 24` hesapla. Bu sayı neyi gösteriyor?
3. ⭐ Bilerek bir hata yap: `print("merhaba"` (parantezi kapatma). Hata mesajında ne yazıyor?
4. ⭐⭐ `print("a", "b", "c", sep="-")` dene. `sep` neyi değiştiriyor? `sep="🐍"` dene.
5. ⭐⭐ Yıldızlardan (`*`) kendi adının baş harfini çizen bir program yaz.

## 🛠️ Dünyanın Projesi: Pito'nun İlk Sözleri

[`merhaba.py`](merhaba.py): Pito'nun açılış ekranı. Çalıştır, sonra kendi açılış ekranını tasarla!

---

**➡️ Sonraki Dünya:** [📦 Taşınma Günü](../01-temeller/). Pito'ya bir şeyleri **hatırlamayı** öğretiyoruz.
