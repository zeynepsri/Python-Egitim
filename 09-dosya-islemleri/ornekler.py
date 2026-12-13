"""📔 Dünya 09: Gizli Günlük (Dosya İşlemleri)

Bu dosya yanına geçici bir 'pito_defterleri' klasörü açar, en sonda temizler.
"""
import csv
import json
import shutil
from pathlib import Path

KLASOR = Path(__file__).parent / "pito_defterleri"
KLASOR.mkdir(exist_ok=True)
print("📔 PİTO'NUN DEFTERLERİ\n")

# ===================== TXT =====================
gunluk = KLASOR / "gunluk.txt"

with open(gunluk, "w", encoding="utf-8") as defter:        # Sıfırdan yaz
    defter.write("12 Aralık: Python'da dosya yazmayı öğrendim.\n")
    defter.write("Artık hiçbir şeyi unutmayacağım! 🐘\n")

with open(gunluk, "a", encoding="utf-8") as defter:        # Sona ekle
    defter.write("13 Aralık: 'a' modu eskileri silmiyor, süper.\n")

print("📖 Günlüğü satır satır okuyorum:")
with open(gunluk, encoding="utf-8") as defter:
    for no, satir in enumerate(defter, start=1):
        print(f"  {no}| {satir.rstrip()}")

icerik = gunluk.read_text(encoding="utf-8")
print(f"  → {len(icerik.splitlines())} satır, {len(icerik.split())} kelime")

# --- "w" tuzağını görelim ---
yedek = KLASOR / "yedek.txt"
yedek.write_text("ÇOK ÖNEMLİ 3 YILLIK ANILAR\n", encoding="utf-8")
with open(yedek, "w", encoding="utf-8") as f:
    f.write("yeni not\n")
print("\n🪤 'w' ile açtıktan sonra yedek.txt:", repr(yedek.read_text(encoding="utf-8")), "😱")

# ===================== Sayaç dosyası =====================
sayac_dosyasi = KLASOR / "sayac.txt"
for _ in range(3):   # Programı 3 kere çalıştırmış gibi yapalım
    sayi = int(sayac_dosyasi.read_text()) if sayac_dosyasi.exists() else 0
    sayac_dosyasi.write_text(str(sayi + 1))
print(f"\n🔢 Program {sayac_dosyasi.read_text()} kez çalıştırıldı.")

# ===================== pathlib =====================
print("\n🗺️ pathlib:")
print("  Ad:", gunluk.name, "| Uzantı:", gunluk.suffix, "| Boyut:", gunluk.stat().st_size, "bayt")
print("  Klasördeki .txt'ler:", sorted(p.name for p in KLASOR.glob("*.txt")))

# ===================== CSV =====================
uyku = KLASOR / "uyku.csv"
kayitlar = [
    {"tarih": "2026-12-10", "ruh_hali": "😊", "uyku_saati": 8},
    {"tarih": "2026-12-11", "ruh_hali": "😴", "uyku_saati": 5},
    {"tarih": "2026-12-12", "ruh_hali": "😐", "uyku_saati": 6},
]
with open(uyku, "w", newline="", encoding="utf-8") as f:
    yazici = csv.DictWriter(f, fieldnames=["tarih", "ruh_hali", "uyku_saati"])
    yazici.writeheader()
    yazici.writerows(kayitlar)

print("\n📊 uyku.csv:")
toplam = 0
with open(uyku, encoding="utf-8") as f:
    for satir in csv.DictReader(f):
        print(f"  {satir['tarih']} {satir['ruh_hali']} {satir['uyku_saati']} saat"
              f"  (tipi: {type(satir['uyku_saati']).__name__}!)")
        toplam += int(satir["uyku_saati"])       # metinden sayıya çevir
print(f"  Ortalama uyku: {toplam / len(kayitlar):.1f} saat")

# ===================== JSON =====================
gunluk_json = KLASOR / "gunluk.json"
veri = {
    "sahip": "Pito",
    "sifreli": True,
    "kayitlar": [
        {"tarih": "2026-12-12", "not": "Python öğrendim", "ruh_hali": "😊"},
        {"tarih": "2026-12-13", "not": "JSON çok kolaymış", "ruh_hali": "🤩"},
    ],
    "favori_sayi": None,
}
with open(gunluk_json, "w", encoding="utf-8") as f:
    json.dump(veri, f, ensure_ascii=False, indent=2)

print("\n🧩 gunluk.json dosyasının içi (True → true, None → null):")
print(gunluk_json.read_text(encoding="utf-8"))

with open(gunluk_json, encoding="utf-8") as f:
    okunan = json.load(f)
okunan["kayitlar"].append({"tarih": "2026-12-14", "not": "Yeni gün!", "ruh_hali": "☀️"})
gunluk_json.write_text(json.dumps(okunan, ensure_ascii=False, indent=2), encoding="utf-8")
print("Kayıt sayısı şimdi:", len(json.loads(gunluk_json.read_text(encoding="utf-8"))["kayitlar"]))

# --- Bozuk dosyaya karşı korunmak ---
bozuk = KLASOR / "bozuk.json"
bozuk.write_text("{ bu: düzgün json değil", encoding="utf-8")
try:
    json.loads(bozuk.read_text(encoding="utf-8"))
except json.JSONDecodeError:
    print("🛡️ Bozuk JSON yakalandı, program çökmedi.")

try:
    open(KLASOR / "olmayan.txt", encoding="utf-8")
except FileNotFoundError:
    print("🛡️ Olmayan dosya yakalandı.")

shutil.rmtree(KLASOR)   # Temizlik
