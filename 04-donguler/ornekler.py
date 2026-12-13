"""🏋️ Dünya 04: Spor Salonu (Döngüler)"""

print("🏋️ KAAN HOCA'NIN SALONU\n")

# --- for + range ---
print("💪 10 şınav:")
for tekrar in range(1, 11):
    print(tekrar, end=" ")
print("✅")

print("\n📏 range çeşitleri:")
print("  range(5)         ->", list(range(5)))
print("  range(1, 6)      ->", list(range(1, 6)))
print("  range(0, 20, 5)  ->", list(range(0, 20, 5)))
print("  range(10, 0, -2) ->", list(range(10, 0, -2)))

# --- Metin ve liste gezme ---
print("\n🔤 Harf harf:", end=" ")
for harf in "PİTO":
    print(harf, end=" · ")
print()

for hareket in ["şınav", "mekik", "squat"]:
    print(f"  ▶ Şimdi: {hareket}")

# --- Toplama kalıbı ---
toplam = 0
for sayi in range(1, 101):
    toplam += sayi
print(f"\n➕ 1'den 100'e toplam: {toplam}")

# --- while: yorulana kadar ---
print("\n🏃 Koşu bandı:")
enerji = 100
tur = 0
while enerji > 20:
    tur += 1
    enerji -= 15
    print(f"  Tur {tur}: enerji {enerji}")
print(f"  😮‍💨 {tur} tur koştum, yoruldum!")

# --- break / continue ---
print("\n⏭️ Setler (3'ü atla, 6'da bırak):", end=" ")
for set_no in range(1, 8):
    if set_no == 3:
        continue
    if set_no == 6:
        break
    print(f"Set{set_no}", end=" ")
print()

# --- Asal mı? (for + break + else) ---
sayi = 97
for bolen in range(2, sayi):
    if sayi % bolen == 0:
        print(f"\n🔢 {sayi} asal değil ({bolen}'e bölünüyor)")
        break
else:
    # Döngü break OLMADAN biterse burası çalışır
    print(f"\n🔢 {sayi} asal bir sayı!")

# --- İç içe döngü: haftalık program ---
print("\n📅 3 günlük program:")
for gun in range(1, 4):
    setler = ""
    for set_no in range(1, 5):
        setler += f"[S{set_no}] "
    print(f"  Gün {gun}: {setler}")

# --- Piramit ---
print("\n🔺 Piramit:")
for satir in range(1, 6):
    print(" " * (5 - satir) + "*" * (2 * satir - 1))

# --- enumerate ve zip ---
hareketler = ["şınav", "mekik", "squat"]
tekrarlar = [20, 30, 15]
print("\n📋 Bugünkü program:")
for no, (hareket, adet) in enumerate(zip(hareketler, tekrarlar), start=1):
    print(f"  {no}. {hareket:<6} x {adet}")

# --- FizzBuzz ---
print("\n🎯 FizzBuzz (1-15):", end=" ")
for i in range(1, 16):
    if i % 15 == 0:
        print("FizzBuzz", end=" ")
    elif i % 3 == 0:
        print("Fizz", end=" ")
    elif i % 5 == 0:
        print("Buzz", end=" ")
    else:
        print(i, end=" ")
print()
