"""🎧 Dünya 05: Çalma Listesi (Listeler ve Tuple'lar)

(Şarkı isimleri tamamen hayal ürünüdür 🎵)
"""

print("🎧 PİTO'NUN PLAYLIST'İ\n")

# --- Oluşturma ve erişim ---
playlist = ["Yağmur Sonrası", "Gece Otobüsü", "Kadıköy Rüzgarı"]
print("İlk şarkı :", playlist[0])
print("Son şarkı :", playlist[-1])
print("İlk ikisi :", playlist[0:2])
print("Kaç şarkı :", len(playlist))

# --- Değiştirme ---
playlist[1] = "Sabah Vapuru"
print("\n✏️ 2. şarkı değişti:", playlist)

# --- Düğmeler ---
playlist.append("Simit Kokusu")
playlist.insert(0, "Açılış Melodisi")
playlist.extend(["Martı Sesi", "Yağmur Sonrası"])
print("\n➕ Eklemelerden sonra:")
for no, sarki in enumerate(playlist, start=1):
    print(f"  {no}. ♪ {sarki}")

print("\n🔍 'Yağmur Sonrası' kaç kere var?", playlist.count("Yağmur Sonrası"))
print("🔍 'Sabah Vapuru' kaçıncı sırada?", playlist.index("Sabah Vapuru"))
print("🔍 'Pito Dansı' listede mi?", "Pito Dansı" in playlist)

playlist.remove("Yağmur Sonrası")     # İlk bulduğunu siler
cikan = playlist.pop()                # Sonuncuyu çıkarır
print(f"\n❌ Sildim, ⏏️ çıkardım: {cikan}")
print("   Şimdi:", playlist)

# --- sort vs sorted ---
sirali_kopya = sorted(playlist)
print("\n🔤 sorted (kopya):", sirali_kopya)
print("   Orijinal aynı :", playlist)
playlist.sort()
print("   sort() sonrası:", playlist)

# --- Sayı listeleri ---
sureler = [215, 187, 242, 198, 260]
toplam = sum(sureler)
print(f"\n⏱️ Toplam süre: {toplam // 60} dk {toplam % 60} sn")
print(f"   En uzun: {max(sureler)} sn | En kısa: {min(sureler)} sn")
print(f"   Ortalama: {toplam / len(sureler):.0f} sn")

# --- Tekrarları sırayı koruyarak silme ---
gecmis = ["A", "B", "A", "C", "B", "D"]
tekil = []
for sarki in gecmis:
    if sarki not in tekil:
        tekil.append(sarki)
print("\n🧹 Tekrarsız dinleme geçmişi:", tekil)

# --- Ortak şarkılar ---
benim = ["A", "B", "C", "D"]
onun = ["C", "D", "E"]
ortak = []
for s in benim:
    if s in onun:
        ortak.append(s)
print("🤝 Ortak sevdiklerimiz:", ortak)

# --- Paylaşılan playlist tuzağı ---
print("\n👯 Tuzak:")
benim = ["Şarkı A", "Şarkı B"]
arkadasimin = benim           # Kopya DEĞİL!
gercek_kopya = benim.copy()   # Gerçek kopya
arkadasimin.append("Şarkı C")
print("  benim       :", benim, "😱")
print("  gerçek kopya:", gercek_kopya, "✅")

# --- Bubble sort (sort kullanmadan) ---
sayilar = [64, 34, 25, 12, 22]
n = len(sayilar)
for i in range(n):
    for j in range(n - i - 1):
        if sayilar[j] > sayilar[j + 1]:
            sayilar[j], sayilar[j + 1] = sayilar[j + 1], sayilar[j]
print("\n🫧 Bubble sort:", sayilar)

# --- Tuple: basılmış albüm ---
album = ("İntro", "Ana Tema", "Final")
print("\n💿 Albüm:", album, "| İlk parça:", album[0])
try:                        # try'ı Dünya 08'de öğreneceğiz
    album[0] = "Remix"
except TypeError as hata:
    print("   Albüm değiştirilemez:", hata)

# --- Unpacking ---
sanatci, sarki, yil = ("Pito", "Robot Dansı", 2026)
print(f"\n📦 {sanatci} - {sarki} ({yil})")

ilk, *orta, son = [1, 2, 3, 4, 5]
print(f"   ilk={ilk}, orta={orta}, son={son}")

# --- İç içe liste: albüm rafı ---
raf = [
    ["Yaz Albümü", 2024, 12],
    ["Kış Albümü", 2025, 9],
]
for ad, yil, parca in raf:
    print(f"📀 {ad} ({yil}) - {parca} parça")
