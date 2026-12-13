"""🚦 Dünya 03: Yol Ayrımı (Koşullar)"""

print("🚲 PİTO YOLA ÇIKIYOR\n")

# --- if / else ---
yagmur_var = False
if yagmur_var:
    print("☕ Kafeye giriyorum")
else:
    print("🏞️ Parka devam ediyorum")

# --- if / elif / else ---
sicaklik = 23
if sicaklik > 30:
    plan = "🏖️ Deniz"
elif sicaklik > 20:
    plan = "🏞️ Park"
elif sicaklik > 10:
    plan = "☕ Kafe"
else:
    plan = "🏠 Battaniye"
print(f"Hava {sicaklik}°C → Plan: {plan}")

# --- Sıralama tuzağı ---
sicaklik = 35
if sicaklik > 10:
    print("❌ Yanlış sıralama: Kafe (deniz yolu hiç kontrol edilmedi!)")
elif sicaklik > 30:
    print("Deniz")

# --- and / or / not ---
yas, ehliyet = 20, True
if yas >= 18 and ehliyet:
    print("🚗 Arabayı kullanabilirsin")

gun = "Pazar"
if gun == "Cumartesi" or gun == "Pazar":
    print("😴 Hafta sonu, alarm yok!")

if 18 <= yas <= 25:
    print("🎓 Öğrenci indirimi geçerli")

# --- Artık yıl ---
yil = 2028
if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print(f"📅 {yil} artık yıl, Şubat 29 gün")
else:
    print(f"📅 {yil} artık yıl değil")

# --- Üç sayının en büyüğü ---
a, b, c = 12, 47, 33
if a >= b and a >= c:
    en_buyuk = a
elif b >= c:
    en_buyuk = b
else:
    en_buyuk = c
print("🏆 En büyük:", en_buyuk)

# --- "Boş" şeyler False sayılır ---
print("\n🫥 Hangileri True sayılır?")
print("  0    →", bool(0))
print("  7    →", bool(7))
print("  ''   →", bool(""))
print("  'a'  →", bool("a"))
print("  None →", bool(None))

isim = ""
if not isim:
    print("  İsim boş bırakılmış! 😤")

# --- Tek satırlık tabela ---
yas = 16
print("\nDurum:", "reşit" if yas >= 18 else "reşit değil")

# --- match: AVM asansörü ---
for tus in ["0", "2", "3", "9"]:   # Döngüyü sonraki dünyada öğreneceğiz :)
    match tus:
        case "0":
            kat = "🏪 Market"
        case "1" | "2":
            kat = "👕 Giyim"
        case "3":
            kat = "🍔 Yemek katı"
        case _:
            kat = "❓ Böyle bir kat yok"
    print(f"🛗 [{tus}] → {kat}")
