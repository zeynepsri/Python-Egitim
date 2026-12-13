"""🧰 Dünya 10: Alet Çantası (Modüller ve Standart Kütüphane)"""
import math
import random
import string
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from itertools import combinations

import pito_aletleri                     # Kendi modülümüz (import edilince içindeki print çalışır!)
from pito_aletleri import kdv_ekle, yildizla

print("\n🧰 AHMET BEY'İN ALET ÇANTASI\n")

# --- Kendi aletlerimiz ---
print(pito_aletleri.selamla("Deniz"))
print("100 TL + KDV =", kdv_ekle(100), "TL")
print(yildizla("Kendi modülüm!"))
print("Bu dosyanın __name__'i:", __name__)

# --- math ---
print("\n📐 math")
print("  √144 =", math.sqrt(144))
print("  π ≈", round(math.pi, 5))
print("  4.1 yukarı yuvarla:", math.ceil(4.1), "| 4.9 aşağı:", math.floor(4.9))
print("  10 kişi, 4'lük masalar → kaç masa?", math.ceil(10 / 4))

# --- random ---
print("\n🎲 random")
random.seed(2026)   # Aynı sonuçları görmek için "tohum" (gerçek oyunlarda kullanma)
print("  Zar:", random.randint(1, 6), random.randint(1, 6))
print("  Kura:", random.choice(["Ali", "Ayşe", "Can", "Ece"]))
kartlar = ["♠A", "♥K", "♦Q", "♣J"]
random.shuffle(kartlar)
print("  Karışık deste:", kartlar)
print("  Piyangodan 3 numara:", random.sample(range(1, 50), 3))

# --- datetime ---
print("\n📅 datetime")
bugun = date.today()
yilbasi = date(bugun.year + 1, 1, 1)
print(f"  Bugün: {bugun:%d.%m.%Y}")
print(f"  Yılbaşına {(yilbasi - bugun).days} gün var 🎄")
print(f"  2 hafta sonra: {bugun + timedelta(weeks=2):%d.%m.%Y}")
print("  Metinden tarih:", datetime.strptime("29.10.1923", "%d.%m.%Y").date())

# --- collections ---
print("\n🧮 collections")
tekerleme = "şu köşe yaz köşesi şu köşe kış köşesi"
print("  En sık 2 kelime:", Counter(tekerleme.split()).most_common(2))

ogrenciler = [("Ali", "A sınıfı"), ("Ayşe", "B sınıfı"), ("Can", "A sınıfı")]
siniflar = defaultdict(list)          # Olmayan anahtar sorulunca boş liste açar
for isim, sinif in ogrenciler:
    siniflar[sinif].append(isim)
print("  Sınıflar:", dict(siniflar))

# --- itertools ---
print("\n🔁 itertools")
takim = ["Ali", "Ayşe", "Can", "Ece"]
ikililer = list(combinations(takim, 2))
print(f"  {len(takim)} kişiden {len(ikililer)} farklı ikili:", ikililer)

# --- string ---
print("\n🔤 string")
print("  Harfler:", string.ascii_lowercase)
print("  Rakamlar:", string.digits)

# --- sys ---
print("\n🐍 Python sürümü:", sys.version.split()[0])
