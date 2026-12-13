"""🃏 Dünya 06: Çıkartma Albümü (Sözlükler ve Kümeler)"""

print("🃏 EFSANE ROBOTLAR ÇIKARTMA ALBÜMÜ\n")

# ===================== SÖZLÜK =====================
album = {7: "Demir Dev", 42: "Volt Kız", 99: "Paslı Pete"}
print("42 numara:", album[42])
print("150 numara:", album.get(150, "Boş kutu 📭"))

album[150] = "Yıldız Kedi"         # ekle
album[7] = "Demir Dev (Altın) ✨"   # değiştir
del album[99]                       # sil
print("\nAlbüm şimdi:")
for numara, robot in album.items():
    print(f"  #{numara:>3}: {robot}")

# --- Metin anahtarlı sözlük ---
robot = {"ad": "Volt Kız", "guc": 87, "hiz": 92, "nadir_mi": True}
print(f"\n🤖 {robot['ad']} | Güç {robot['guc']} | Hız {robot['hiz']}")
robot["guc"] += 5
robot["ozel_yetenek"] = "Şimşek"
print("   Güncel:", robot)
print("   Anahtarlar:", list(robot.keys()))
print("   'hiz' var mı?", "hiz" in robot)

# --- Sayma kalıbı ---
yigin = [7, 42, 7, 99, 7, 42, 13]
sayac = {}
for numara in yigin:
    sayac[numara] = sayac.get(numara, 0) + 1
print("\n🧮 Hangisinden kaç tane:", sayac)

# En çok olanı bul
en_cok = max(sayac, key=sayac.get)
print(f"   En çok: #{en_cok} ({sayac[en_cok]} tane)")

# --- Kelime sayma ---
cumle = "bir berber bir berbere gel beraber bir berber dükkanı açalım demiş"
kelimeler = {}
for kelime in cumle.split():
    kelimeler[kelime] = kelimeler.get(kelime, 0) + 1
print("\n📝 Tekerleme sayımı:", kelimeler)

# --- İç içe sözlük ---
koleksiyon = {
    "Pito": {"sayfa": 12, "eksik": 34},
    "Ece": {"sayfa": 18, "eksik": 3},
}
print("\n👥 Koleksiyoncular:")
for kisi, bilgi in koleksiyon.items():
    print(f"  {kisi}: {bilgi['sayfa']} sayfa dolu, {bilgi['eksik']} eksik")

# --- En yüksek not ---
notlar = {"Ali": 78, "Ayşe": 94, "Can": 88}
birinci = max(notlar, key=notlar.get)
print(f"\n🏆 Birinci: {birinci} ({notlar[birinci]})")

# ===================== KÜME =====================
print("\n🎴 KÜMELER")
elimdekiler = [7, 42, 7, 99, 7, 42, 13]
farkli = set(elimdekiler)
print("  Elimdeki yığın:", elimdekiler, f"({len(elimdekiler)} tane)")
print("  Farklı olanlar:", farkli, f"({len(farkli)} çeşit)")

pito = {1, 2, 3, 4, 5}
ece = {4, 5, 6, 7}
print("\n🔄 Takas matematiği")
print("  İkimizde de var   (&):", pito & ece)
print("  Toplam sahip     (|):", pito | ece)
print("  Ece'de var bende yok:", ece - pito, "← bunları isterim!")
print("  Bende var Ece'de yok:", pito - ece, "← bunları verebilirim")
print("  Sadece birimizde (^):", pito ^ ece)

pito.add(6)
pito.discard(100)   # Yok ama hata vermez
print("  Pito 6'yı aldı:", pito)

# Boş küme tuzağı
print("\n🪤 type({}) =", type({}), "| type(set()) =", type(set()))

# --- Film zevkleri ---
ali_film = {"Uzay Yolcusu", "Robot Aşkı", "Kayıp Şehir"}
ayse_film = {"Robot Aşkı", "Deniz Altı", "Kayıp Şehir"}
print("\n🎬 Ortak filmler:", ali_film & ayse_film)
