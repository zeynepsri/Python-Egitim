# 🔌 Dünya 00: Pito'nun İlk Sözleri
# Çalıştır:  python merhaba.py

# --- Pito uyanıyor ---
print("*bzzzt* ... *bip*")
print()  # Boş print = boş satır

# --- Çok satırlı yazı için üç tırnak ---
print(r"""
    .-----------.
    |  O     O  |
    |     ^     |
    '-----+-----'
     .----+----.
   --|  P  Y   |--
     '---------'
""")

print("Merhaba! Ben Pito.")
print("Python öğrenmene yardım edeceğim.")

# --- print birden fazla şeyi aynı anda yazabilir ---
print("Bugün", "çok", "güzel", "bir", "gün")

# --- sep: aralarına ne koyalım? ---
print("Python", "kolay", "eğlenceli", sep=" 🐍 ")

# --- end: satır sonuna ne koyalım? (normalde "alt satıra geç") ---
print("Yükleniyor", end="")
print(".", end="")
print(".", end="")
print(".")
print("Hazırım! 🚀")

# --- Sayılarla matematik (tırnaksız!) ---
print("Bir yılda", 365 * 24, "saat var.")

# Tırnak içindeyse matematik yapılmaz, olduğu gibi yazılır:
print("365 * 24")
