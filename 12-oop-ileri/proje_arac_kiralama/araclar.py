"""🚗 Araç modelleri: soyut Arac ve ondan türeyen araçlar."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class Arac(ABC):
    """Tüm araçların ana şasisi. Doğrudan üretilemez."""

    simge = "🚘"

    def __init__(self, plaka, marka, model, km=0, kiralayan=None):
        self.plaka = plaka
        self.marka = marka
        self.model = model
        self._km = km
        self.kiralayan = kiralayan          # Müşteri adı ya da None

    # ---------- property ----------
    @property
    def km(self):
        return self._km

    @km.setter
    def km(self, yeni):
        if yeni < self._km:
            raise ValueError(f"🚨 {self.plaka}: kilometre geri sarılamaz! ({self._km} → {yeni})")
        self._km = yeni

    @property
    def musait_mi(self):
        return self.kiralayan is None

    # ---------- Her alt sınıfın YAZMAK ZORUNDA olduğu sözleşme ----------
    @property
    @abstractmethod
    def gunluk_ucret(self):
        """TL cinsinden günlük kira."""

    @property
    @abstractmethod
    def gerekli_ehliyet(self):
        """Gereken ehliyet sınıfı: 'A', 'B', 'C'..."""

    # ---------- Ortak davranış ----------
    def depozito(self):
        return self.gunluk_ucret * 3

    def kira_hesapla(self, gun):
        tutar = self.gunluk_ucret * gun
        if gun >= 7:
            tutar *= 0.85               # Haftalık kiralamada %15 indirim
        return round(tutar, 2)

    def to_dict(self):
        veri = {k.lstrip("_"): v for k, v in vars(self).items()}
        veri["tur"] = type(self).__name__
        return veri

    def __str__(self):
        durum = "✅ Müsait" if self.musait_mi else f"🔑 {self.kiralayan}"
        ad = f"{self.marka} {self.model}"
        return (f"{self.simge} {self.plaka:<11} {ad:<15} "
                f"{self.gunluk_ucret:>6.0f} TL/gün  {self.km:>7,} km  {durum}")


class Otomobil(Arac):
    simge = "🚗"
    SINIF_UCRETLERI = {"ekonomi": 1200, "konfor": 1900, "lüks": 3500}

    def __init__(self, plaka, marka, model, sinif="ekonomi", **kwargs):
        super().__init__(plaka, marka, model, **kwargs)
        self.sinif = sinif

    @property
    def gunluk_ucret(self):
        return self.SINIF_UCRETLERI[self.sinif]

    @property
    def gerekli_ehliyet(self):
        return "B"


class Motosiklet(Arac):
    simge = "🏍️"

    def __init__(self, plaka, marka, model, motor_cc=125, **kwargs):
        super().__init__(plaka, marka, model, **kwargs)
        self.motor_cc = motor_cc

    @property
    def gunluk_ucret(self):
        return 500 + self.motor_cc       # Motor büyüdükçe pahalı

    @property
    def gerekli_ehliyet(self):
        return "A2" if self.motor_cc <= 400 else "A"

    def depozito(self):                  # Motosiklette depozito daha yüksek (override)
        return self.gunluk_ucret * 5


class Karavan(Arac):
    simge = "🚐"

    def __init__(self, plaka, marka, model, yatak=4, **kwargs):
        super().__init__(plaka, marka, model, **kwargs)
        self.yatak = yatak

    @property
    def gunluk_ucret(self):
        return 2500 + self.yatak * 300

    @property
    def gerekli_ehliyet(self):
        return "B"

    def kira_hesapla(self, gun):
        if gun < 3:
            raise ValueError("🚐 Karavan en az 3 günlük kiralanır")
        return super().kira_hesapla(gun) + 750   # + temizlik ücreti


@dataclass
class Musteri:
    ad: str
    ehliyetler: set[str] = field(default_factory=set)

    def surebilir_mi(self, arac: Arac) -> bool:
        return arac.gerekli_ehliyet in self.ehliyetler


TURLER = {"Otomobil": Otomobil, "Motosiklet": Motosiklet, "Karavan": Karavan}


def aractan_olustur(veri):
    """JSON'dan gelen sözlüğü doğru sınıfa çevirir."""
    veri = dict(veri)
    sinif = TURLER[veri.pop("tur")]
    return sinif(**veri)
