"""Veri modelleri."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import date
from enum import Enum


class Kategori(str, Enum):
    MARKET = "market"
    ULASIM = "ulaşım"
    FATURA = "fatura"
    KIRA = "kira"
    EGLENCE = "eğlence"
    SAGLIK = "sağlık"
    EGITIM = "eğitim"
    DIGER = "diğer"

    @classmethod
    def bul(cls, deger: str) -> "Kategori":
        """Büyük/küçük harf duyarsız kategori eşleştirme."""
        deger = deger.strip().lower()
        for k in cls:
            if k.value == deger or k.name.lower() == deger:
                return k
        gecerli = ", ".join(k.value for k in cls)
        raise ValueError(f"Geçersiz kategori: '{deger}'. Geçerli değerler: {gecerli}")


@dataclass
class Harcama:
    tutar: float
    kategori: Kategori
    aciklama: str = ""
    tarih: date = field(default_factory=date.today)
    id: int | None = None

    def __post_init__(self) -> None:
        # dataclass oluşturulduktan hemen sonra çalışır: doğrulama için ideal
        if self.tutar <= 0:
            raise ValueError("Tutar pozitif olmalıdır")
        self.tutar = round(float(self.tutar), 2)
        if isinstance(self.kategori, str):
            self.kategori = Kategori.bul(self.kategori)
        if isinstance(self.tarih, str):
            self.tarih = date.fromisoformat(self.tarih)

    def to_dict(self) -> dict:
        veri = asdict(self)
        veri["kategori"] = self.kategori.value
        veri["tarih"] = self.tarih.isoformat()
        return veri

    @classmethod
    def from_dict(cls, veri: dict) -> "Harcama":
        return cls(**veri)
