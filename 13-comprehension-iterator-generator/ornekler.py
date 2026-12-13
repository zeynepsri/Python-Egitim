"""🥙 Dünya 13: Döner Ustası (Comprehension, Iterator, Generator)"""
import sys
from itertools import count, islice

print("🥙 USTA RIZA'NIN DÖNER DÜKKÂNI\n")

# ===================== COMPREHENSION =====================
fiyatlar = [120, 150, 95, 180, 210]

kdvli = [f * 1.2 for f in fiyatlar]
ucuzlar = [f for f in fiyatlar if f < 150]
etiketler = ["pahalı" if f > 150 else "uygun" for f in fiyatlar]

print("KDV'li     :", kdvli)
print("Ucuzlar    :", ucuzlar)
print("Etiketler  :", etiketler)

menu = ["Tavuk Dürüm", "Et Dürüm", "İskender", "Ayran"]
print("Uzunluklar :", {yemek: len(yemek) for yemek in menu})
print("Kısa adlar :", {yemek for yemek in menu if len(yemek) < 9})
print("15'in katları:", [x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0])

# İç içe: masa x sandalye
masalar = [[f"M{m}S{s}" for s in range(1, 3)] for m in range(1, 4)]
print("Masalar    :", masalar)
print("Düz liste  :", [sandalye for masa in masalar for sandalye in masa])

# ===================== ITERATOR =====================
print("\n🔔 Sıramatik:")
sira = iter(["dürüm", "porsiyon", "iskender"])
print("  ", next(sira), "|", next(sira), "|", next(sira))
try:
    next(sira)
except StopIteration:
    print("   Sırada kimse kalmadı (StopIteration)")


class Siramatik:
    """Kendi iterator sınıfımız: __iter__ + __next__"""

    def __init__(self, son):
        self.no = 0
        self.son = son

    def __iter__(self):
        return self

    def __next__(self):
        if self.no >= self.son:
            raise StopIteration
        self.no += 1
        return f"#{self.no:03d}"


print("   Sınıf ile:", list(Siramatik(4)))


# ===================== GENERATOR =====================
def istendikce_kes(n):
    for i in range(1, n + 1):
        print(f"     🔪 (usta {i}. porsiyonu kesiyor)")
        yield f"🥙 Porsiyon {i}"


print("\n🥙 Generator:")
dukkan = istendikce_kes(500)
print("   Dükkân açıldı, ama henüz hiçbir şey kesilmedi!")
print("   Müşteri 1 aldı:", next(dukkan))
print("   Müşteri 2 aldı:", next(dukkan))
print("   (Kalan 498 porsiyon hâlâ şişte, sıcacık 🔥)")


# --- Sonsuz numaratör ---
def siparis_numarasi(baslangic=1):
    no = baslangic
    while True:
        yield f"#{no:04d}"
        no += 1


numarator = siparis_numarasi()
print("\n🎫 Fiş numaraları:", [next(numarator) for _ in range(3)])
print("   islice ile 5 tane daha:", list(islice(numarator, 5)))


def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


print("🌀 İlk 12 Fibonacci:", list(islice(fibonacci(), 12)))


# --- Parçalama ---
def parcala(liste, n):
    for i in range(0, len(liste), n):
        yield liste[i:i + n]


siparisler = [f"S{i}" for i in range(1, 11)]
print("\n🛵 Kuryelere 3'erli paketler:", list(parcala(siparisler, 3)))


# --- yield from ---
def tum_subeler():
    yield from ["Kadıköy", "Beşiktaş"]
    yield from ("Bakırköy",)


print("🏪 Şubeler:", list(tum_subeler()))

# --- Bellek karşılaştırması ---
liste = [x for x in range(1_000_000)]
gen = (x for x in range(1_000_000))
print(f"\n💾 Liste: {sys.getsizeof(liste):>11,} bayt 🐘")
print(f"💾 Gen  : {sys.getsizeof(gen):>11,} bayt 🐜")
print("   Toplamları aynı mı?", sum(liste) == sum(x for x in range(1_000_000)))

# --- Mini pipeline ---
kasa = [
    "Kadıköy|Tavuk Dürüm|TAMAM|190",
    "Beşiktaş|İskender|IPTAL|320",
    "Kadıköy|Et Dürüm|TAMAM|260",
    "Bakırköy|Ayran|TAMAM|40",
]
gecerliler = (satir for satir in kasa if "IPTAL" not in satir)
tutarlar = (float(satir.split("|")[-1]) for satir in gecerliler)
print(f"\n🏭 Pipeline toplamı (iptaller hariç): {sum(tutarlar):.0f} TL")

# --- any / all ---
print("200 TL üstü ürün var mı?", any(f > 200 for f in fiyatlar))
print("Hepsi 100 TL üstü mü?   ", all(f > 100 for f in fiyatlar))

# --- itertools.count ---
print("⏰ Fırın kontrol saatleri:", end=" ")
for dakika in count(start=0, step=15):
    if dakika > 60:
        break
    print(f"{dakika}dk", end=" ")
print()
