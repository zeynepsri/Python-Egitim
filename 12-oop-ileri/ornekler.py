"""🚗 Dünya 12: Araba Fabrikası (Kalıtım, Polimorfizm ve fazlası)"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

print("🏭 PİTO OTOMOTİV FABRİKASI\n")


# ===================== Soyut ana şasi =====================
class Arac(ABC):
    tekerlek = 4

    def __init__(self, marka, model):
        self.marka = marka
        self.model = model
        self._km = 0

    # --- property: kilometre geri sarılamaz ---
    @property
    def km(self):
        return self._km

    @km.setter
    def km(self, yeni):
        if yeni < self._km:
            raise ValueError("🚨 Kilometre geri sarılamaz!")
        self._km = yeni

    def yol_al(self, mesafe):
        self.km += mesafe            # setter üzerinden geçer

    def korna(self):
        return "Düt!"

    @abstractmethod
    def yakit_tuketimi(self, km):
        """Her alt sınıf kendi hesabını YAZMAK ZORUNDA."""

    def __str__(self):
        return f"{type(self).__name__:<10} {self.marka} {self.model} ({self.km} km)"


# ===================== Türetilen araçlar =====================
class Otomobil(Arac):
    def yakit_tuketimi(self, km):
        return km * 0.065

    @classmethod
    def ruhsattan(cls, metin):
        marka, model = metin.split("/")
        return cls(marka.strip(), model.strip())

    @staticmethod
    def plaka_gecerli_mi(plaka):
        return len(plaka.replace(" ", "")) in (7, 8)


class Motosiklet(Arac):
    tekerlek = 2                         # Sınıf niteliğini ezdik

    def korna(self):
        return "Bip bip! 🛵"

    def yakit_tuketimi(self, km):
        return km * 0.03


class Kamyon(Arac):
    tekerlek = 10

    def __init__(self, marka, model, kapasite_ton):
        super().__init__(marka, model)   # Önce ana şasi
        self.kapasite_ton = kapasite_ton
        self.yuk = 0

    def yukle(self, ton):
        if self.yuk + ton > self.kapasite_ton:
            raise ValueError(f"Kapasite {self.kapasite_ton} ton, aşılıyor!")
        self.yuk += ton

    def korna(self):
        return "DÖÖÖÖÖT! 🚛"

    def yakit_tuketimi(self, km):
        return km * (0.25 + self.yuk * 0.01)   # Yük arttıkça tüketim artar


# ===================== Polimorfizm =====================
otopark = [
    Otomobil("Togg", "T10X"),
    Motosiklet("Honda", "PCX"),
    Kamyon("BMC", "Pro 1846", 20),
]
otopark[2].yukle(15)

print("🎺 Korna testi (aynı soru, farklı cevap):")
for arac in otopark:
    arac.yol_al(100)
    print(f"  {arac} | {arac.tekerlek} teker | {arac.korna():<12}"
          f" | 100 km'de {arac.yakit_tuketimi(100):.1f} L")

# --- Soyut sınıf üretilemez ---
try:
    Arac("Hayali", "Araç")
except TypeError as h:
    print("\n📐 Soyut sınıf:", h)

# --- property koruması ---
try:
    otopark[0].km = 10
except ValueError as h:
    print("🎛️", h)

# --- classmethod / staticmethod ---
araba = Otomobil.ruhsattan("Renault / Clio")
print("\n🏭 Ruhsattan üretildi:", araba)
print("🔢 '34 ABC 123' geçerli plaka mı?", Otomobil.plaka_gecerli_mi("34 ABC 123"))

# --- isinstance ---
print("\n🔍 Togg bir Otomobil mi?", isinstance(otopark[0], Otomobil),
      "| Bir Arac mı?", isinstance(otopark[0], Arac),
      "| Kamyon bir Arac türü mü?", issubclass(Kamyon, Arac))


# ===================== Sihirli metotlar =====================
class Filo:
    def __init__(self, ad, araclar=None):
        self.ad = ad
        self.araclar = list(araclar or [])

    def __len__(self):
        return len(self.araclar)

    def __iter__(self):
        return iter(self.araclar)

    def __contains__(self, marka):
        return any(a.marka == marka for a in self.araclar)

    def __add__(self, diger):
        return Filo(f"{self.ad}+{diger.ad}", self.araclar + diger.araclar)

    def __getitem__(self, i):
        return self.araclar[i]

    def __str__(self):
        return f"🚘 {self.ad} filosu ({len(self)} araç)"


istanbul = Filo("İstanbul", otopark[:2])
ankara = Filo("Ankara", [otopark[2], araba])
buyuk = istanbul + ankara
print(f"\n{istanbul} + {ankara} = {buyuk}")
print("  Filoda Togg var mı?", "Togg" in buyuk, "| İlk araç:", buyuk[0].marka)
for a in buyuk:
    print("   •", a)


# ===================== dataclass =====================
@dataclass(order=True)
class Parca:
    fiyat: float
    ad: str = field(compare=False)
    stok: int = field(default=0, compare=False)
    uyumlu: list[str] = field(default_factory=list, compare=False)


parcalar = [
    Parca(850, "Fren balatası", 12, ["Clio", "Egea"]),
    Parca(4200, "Akü", 3),
    Parca(320, "Silecek", 40),
]
print("\n📋 Parçalar fiyata göre (dataclass order=True ile):")
for p in sorted(parcalar):
    print(f"  {p.fiyat:>6.0f} TL  {p.ad:<14} stok: {p.stok}")
print("  repr:", parcalar[1])
