# 🎧 Dünya 05: Çalma Listesi
### Listeler ve Tuple'lar

> 🧠 **Akılda Kalsın:** Liste = **playlist.** Şarkı eklersin, çıkarırsın, karıştırırsın, sıralarsın. Tuple = **basılmış albüm.** Sırası ve şarkıları bir daha değişmez.

---

## 🎬 Sahne

Pito yolculuk için müzik hazırlıyor.

> 🤖 **Pito:** 30 şarkı dinleyeceğim. O zaman 30 tane değişken açayım:
> ```python
> sarki1 = "Yağmur Sonrası"
> sarki2 = "Gece Otobüsü"
> sarki3 = ...
> ```
> 🤖 **Pito:** ...dur bir dakika. Telefonumda böyle mi yapıyorum? Hayır! **Tek bir playlist** var, içinde bütün şarkılar **sırayla** duruyor.

İşte liste tam olarak bu.

---

## 📃 Liste Oluşturmak

```python
playlist = ["Yağmur Sonrası", "Gece Otobüsü", "Kadıköy Rüzgarı"]
```

- Köşeli parantez `[ ]` içinde, virgülle ayrılmış elemanlar.
- İçine her şey konabilir: `[3, "pito", True, 2.5]`
- Boş playlist: `bos = []`

```
  playlist:  ┌──────────────────┬───────────────┬─────────────────┐
             │ "Yağmur Sonrası" │ "Gece Otobüsü"│"Kadıköy Rüzgarı"│
             └──────────────────┴───────────────┴─────────────────┘
  sıra:              0                 1                2
```

Tanıdık geldi mi? **Metinlerdeki boncuklar gibi!** İndeksleme ve dilimleme aynen çalışır:

```python
playlist[0]       # "Yağmur Sonrası"     → ilk şarkı
playlist[-1]      # "Kadıköy Rüzgarı"    → son şarkı
playlist[0:2]     # ilk 2 şarkı
len(playlist)     # 3 → kaç şarkı var?
```

**Ama büyük bir fark var:** Liste **değiştirilebilir!**

```python
playlist[1] = "Sabah Vapuru"    # 2. şarkıyı değiştirdim ✅
```

---

## 🎛️ Playlist Düğmeleri (Liste Metotları)

| Düğme | Ne yapar? | Örnek |
|---|---|---|
| ➕ `append(x)` | **Sona** ekle | `playlist.append("Simit Kokusu")` |
| 📌 `insert(i, x)` | **Araya** ekle | `playlist.insert(0, "Açılış")` → en başa |
| 📚 `extend(liste)` | Başka playlist'i **sona yapıştır** | `playlist.extend(arkadas_listesi)` |
| ❌ `remove(x)` | İsmiyle **sil** (ilk bulduğunu) | `playlist.remove("Gece Otobüsü")` |
| ⏏️ `pop(i)` | Sıradan **çıkar ve ver** | `son = playlist.pop()` |
| 🔤 `sort()` | **Sırala** | `playlist.sort()` |
| 🔄 `reverse()` | **Ters çevir** | `playlist.reverse()` |
| 🔍 `index(x)` | Kaçıncı sırada? | `playlist.index("Sabah Vapuru")` |
| 🔢 `count(x)` | Kaç kere var? | `playlist.count("Yağmur Sonrası")` |
| 🧹 `clear()` | Hepsini sil | `playlist.clear()` |

```python
"Gece Otobüsü" in playlist    # True/False → listede var mı?
```

### Döngüyle Gezmek

Önceki dünyadaki `for` burada parlıyor:

```python
for no, sarki in enumerate(playlist, start=1):
    print(f"{no}. ♪ {sarki}")
```

### Sayı Listeleri İçin Hazır Araçlar

```python
sureler = [215, 187, 242, 198]     # saniye cinsinden
sum(sureler)      # 842  → toplam süre
max(sureler)      # 242  → en uzun şarkı
min(sureler)      # 187
sorted(sureler)   # [187, 198, 215, 242]  → sıralı YENİ liste
```

> 🪤 **Pito'nun Tuzağı: `sort()` mu `sorted()` mu?**
> ```python
> playlist.sort()               # Listenin KENDİSİNİ sıralar, hiçbir şey döndürmez (None)
> yeni = sorted(playlist)       # Orijinale dokunmaz, sıralı bir KOPYA verir
>
> playlist = playlist.sort()    # ❌ playlist artık None! Bütün şarkılar gitti 😱
> ```

---

## 👯 Paylaşılan Playlist Tuzağı

Bu, Pito'nun en çok canını yakan tuzaktır:

```python
benim = ["Şarkı A", "Şarkı B"]
arkadasimin = benim                  # "Aynı listeyi kopyaladım" sanıyorsun...
arkadasimin.append("Şarkı C")

print(benim)    # ['Şarkı A', 'Şarkı B', 'Şarkı C']  😱 Benimkine de eklendi!
```

**Neden?** `=` listeyi kopyalamaz! Sadece **aynı playlist'e ikinci bir isim** verir. Ortak (collaborative) playlist gibi: biri ekleyince herkesinkine eklenir.

```
  benim ──────┐
              ├──► ["Şarkı A", "Şarkı B", "Şarkı C"]
  arkadasimin ┘
```

Gerçek kopya için:

```python
arkadasimin = benim.copy()     # ✅ Ayrı bir playlist
```

---

## 💿 Tuple: Basılmış Albüm

Bazı listeler **asla değişmemeli.** Bir albüm basıldıktan sonra şarkı sırası değişmez.

```python
albüm = ("İntro", "Ana Tema", "Final")     # Normal parantez ( )
albüm[0]           # "İntro" ✅ okumak serbest
albüm[0] = "X"     # ❌ TypeError: tuple değiştirilemez
```

Ne zaman tuple?
- **Değişmemesi gereken** şeyler: koordinat `(41.0, 29.0)`, RGB renk `(255, 0, 0)`, haftanın günleri
- Bir fonksiyondan birden fazla değer döndürürken (Dünya 07'de göreceğiz)

> 🪤 **Pito'nun Tuzağı:** Tek elemanlı tuple için **virgül şart!**
> ```python
> tek = ("Single",)     # ✅ tuple
> tek = ("Single")      # ❌ bu sadece parantez içinde bir metin
> ```

### Paketi Açmak (Unpacking)

```python
sanatci, sarki, yil = ("Pito", "Robot Dansı", 2026)
print(sanatci)    # Pito

ilk, *orta, son = [1, 2, 3, 4, 5]
# ilk = 1, orta = [2, 3, 4], son = 5
```

---

## 🎒 Çantana Koy

```python
liste = [a, b, c]           tup = (a, b, c)
liste[0]   liste[-1]   liste[1:3]   len(liste)
liste[0] = x                # sadece liste! tuple'da olmaz

.append(x)  .insert(i, x)  .extend(l)
.remove(x)  .pop()  .pop(i)  .clear()
.sort()  .reverse()  .index(x)  .count(x)
x in liste
sum()  min()  max()  sorted()

yeni = liste.copy()         # = ile kopya OLMAZ!
a, b, c = tup               # paketi aç
```

## 🏋️ Sıra Sende

1. ⭐ 5 favori yemeğinden bir liste yap. İlkini, sonunu ve ortadakini yazdır.
2. ⭐ Bir not listesinin ortalamasını bul (`sum` ve `len`).
3. ⭐⭐ Listedeki **tekrar eden** elemanları sil (sırayı koruyarak). `[3, 1, 3, 2, 1]` → `[3, 1, 2]`
4. ⭐⭐ İki listenin **ortak** elemanlarını bul.
5. ⭐⭐ Kullanıcı "bitti" yazana kadar şarkı adı al, sonra listeyi alfabetik sırayla numaralı yazdır.
6. ⭐⭐⭐ `sort()` kullanmadan bir sayı listesini küçükten büyüğe sırala. (İpucu: "Bubble sort" diye araştır. Yan yana iki elemanı karşılaştır, büyük olanı sağa it, tekrarla.)

## 🛠️ Dünyanın Projesi: Pito'nun Playlist Yöneticisi

[`proje_playlist.py`](proje_playlist.py): Şarkı ekle, sil, sırasını değiştir, karıştır (🔀 shuffle), toplam süreyi hesapla, "şimdi çalıyor" ekranıyla sıradaki şarkıya geç. Hepsi listelerle!

---

**➡️ Sonraki Dünya:** [🃏 Çıkartma Albümü](../06-sozlukler-ve-kumeler/). Pito şeyleri **isimle** bulmayı öğreniyor.
