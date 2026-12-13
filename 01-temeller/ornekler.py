"""📦 Dünya 01: Taşınma Günü (Değişkenler ve Veri Tipleri)

Çalıştır, sonra sayıları değiştirip tekrar çalıştır!
"""

print("📦 TAŞINMA GÜNÜ BAŞLIYOR\n")

# --- Etiketli koliler ---
kitap_sayisi = 42
oda = "Salon"
koli_agirligi = 12.5
kirilacak = True
icerik = None  # Henüz ne koyacağımıza karar vermedik

print("Kitap sayısı:", kitap_sayisi)
print("Oda:", oda)

# --- Koli içeriğini değiştirmek ---
kitap_sayisi = kitap_sayisi + 3   # Sahaftan 3 kitap daha
print("Yeni kitap sayısı:", kitap_sayisi)

kitap_sayisi += 1                 # Kısa yazımı (+= : "üstüne ekle")
print("Bir tane daha:", kitap_sayisi)

# --- Kolilerin türleri ---
print("\n🔍 Koli türleri:")
print("kitap_sayisi  ->", type(kitap_sayisi))
print("koli_agirligi ->", type(koli_agirligi))
print("oda           ->", type(oda))
print("kirilacak     ->", type(kirilacak))
print("icerik        ->", type(icerik))

# --- "5" ile 5 aynı şey değil! ---
print("\n🧪 Kâğıt mı, elma mı?")
print('"5" + "5" =', "5" + "5")   # Metin yan yana yapışır
print(" 5  +  5  =", 5 + 5)       # Sayılar toplanır
print('"5" * 3   =', "5" * 3)     # Metni 3 kere tekrarla

# --- Dönüşümler ---
kapi_numarasi = "12"
print("\n🔄 Dönüşümler:")
print("Metinden sayıya:", int(kapi_numarasi) + 1)
print("Sayıdan metne :", str(99) + " numara")
print("int(3.99)     :", int(3.99), " (keser, yuvarlamaz!)")
print("round(3.99)   :", round(3.99), " (yuvarlar)")

# --- İki koliyi aynı anda doldurmak ve yer değiştirmek ---
sol_el, sag_el = "Lamba", "Saksı"
print(f"\n🤲 Sol elimde {sol_el}, sağ elimde {sag_el}")
sol_el, sag_el = sag_el, sol_el
print(f"🔄 Değiştirdim! Sol elimde {sol_el}, sağ elimde {sag_el}")

# --- f-string ile şık etiket ---
koli_no = 7
agirlik = 18.456
print(f"\n🏷️  KOLİ #{koli_no} | Oda: {oda} | Ağırlık: {agirlik:.1f} kg | Kırılacak: {kirilacak}")

# --- Sabitler: Hiç değişmeyecek koliler BÜYÜK HARFLE yazılır (gelenek) ---
KAMYON_KAPASITESI = 80
print(f"🚚 Kamyona en fazla {KAMYON_KAPASITESI} koli sığar.")
