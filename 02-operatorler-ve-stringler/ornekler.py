"""🏪 Dünya 02: Mahalle Bakkalı (Operatörler ve Metinler)"""

print("🏪 HASAN AMCA'NIN BAKKALI\n")

# ===================== HESAP =====================
cay, simit = 15, 10
print("Çay + simit:", cay + simit)
print("6 çay:", 6 * cay)
print("Para üstü (100 TL'den):", 100 - (cay + simit))

# --- Ekmek paylaştırma: /  //  % ---
ekmek, kisi = 7, 3
print(f"\n🍞 {ekmek} ekmek, {kisi} kişi")
print("  Tam bölme  ( / ):", ekmek / kisi)
print("  Kişi başı  ( //):", ekmek // kisi)
print("  Artan      ( % ):", ekmek % kisi)

# --- Dakikayı saate çevir ---
dukkan_acik_dakika = 735
print(f"\n⏰ Dükkân bugün {dukkan_acik_dakika // 60} saat {dukkan_acik_dakika % 60} dakika açık kaldı.")

# --- Kasa: kısa yollar ---
kasa = 500
kasa += 250     # satış
kasa -= 180     # toptancı
print(f"💰 Gün sonu kasa: {kasa} TL")

# ===================== KARŞILAŞTIRMA ve MANTIK =====================
print("\n⚖️ Veresiye kontrolü")
mahalleli = True
borc = 320
print("  Borç 500'den az mı?", borc < 500)
print("  Veresiye olur mu?", mahalleli and borc <= 500)
print("  Tek sayı mı?", borc % 2 != 0)
print("  'açma' tezgâhta var mı?", "açma" in "simit, poğaça, açma")

# ===================== METİNLER =====================
print("\n📿 Harf boncukları")
urun = "POĞAÇA"
print("  İlk boncuk :", urun[0])
print("  Son boncuk :", urun[-1])
print("  İlk 3      :", urun[0:3])
print("  3'ten sonra:", urun[3:])
print("  Ters       :", urun[::-1])
print("  Uzunluk    :", len(urun))

# --- Metotlar ---
etiket = "   taze simit, sıcak poğaça   "
print("\n🏷️ Etiket atölyesi")
print(f"  Orijinal : [{etiket}]")
print(f"  strip    : [{etiket.strip()}]")
print(f"  title    : [{etiket.strip().title()}]")
print(f"  upper    : [{etiket.strip().upper()}]")
print(f"  replace  : [{etiket.strip().replace('taze', 'dünden kalma')}]")

# Metotlar orijinali DEĞİŞTİRMEZ:
etiket.upper()
print(f"  Hâlâ aynı: [{etiket}]")

# --- split ve join ---
siparis = "simit,çay,ayran,çay"
parcalar = siparis.split(",")
print("\n🧾 Sipariş parçaları:", parcalar)
print("   Kaç çay?", siparis.count("çay"))
print("   Birleştir:", " + ".join(parcalar))

# --- Palindrom ---
for kelime in ["kabak", "simit"]:
    print(f"🔄 {kelime} tersten de aynı mı? {kelime == kelime[::-1]}")

# --- E-postadan kullanıcı adı ---
eposta = "hasan.amca@bakkal.com"
print("\n📧 Kullanıcı adı:", eposta[:eposta.find("@")])
print("   Ya da split ile:", eposta.split("@")[0])

# --- Türkçe I sürprizi ---
print("\n🇹🇷 'ISPARTA'.lower() =", "ISPARTA".lower(), "(ı değil i!)")
print("   Düzeltilmiş     =", "ISPARTA".replace("I", "ı").lower())

# --- Özel karakterler ---
print("\nÜrün\tFiyat\nSimit\t10 TL\nÇay\t15 TL")
