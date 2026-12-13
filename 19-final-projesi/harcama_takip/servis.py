"""İş mantığı katmanı: ekleme, filtreleme, raporlama, bütçe kontrolü."""
from __future__ import annotations

import csv
import logging
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .depo import Depo
from .modeller import Harcama, Kategori

logger = logging.getLogger(__name__)


@dataclass
class ButceDurumu:
    kategori: Kategori
    limit: float
    harcanan: float

    @property
    def kalan(self) -> float:
        return round(self.limit - self.harcanan, 2)

    @property
    def yuzde(self) -> float:
        return round(self.harcanan / self.limit * 100, 1) if self.limit else 0.0

    @property
    def asildi_mi(self) -> bool:
        return self.harcanan > self.limit


class HarcamaServisi:
    def __init__(self, depo: Depo) -> None:
        self.depo = depo
        self.butceler: dict[Kategori, float] = {}

    # ---------- Temel işlemler ----------
    def ekle(self, tutar: float, kategori: str | Kategori, aciklama: str = "",
             tarih: date | str | None = None) -> Harcama:
        harcama = Harcama(tutar, kategori, aciklama, tarih or date.today())
        self.depo.ekle(harcama)
        logger.info("Harcama eklendi: #%s %.2f TL (%s)", harcama.id, harcama.tutar,
                    harcama.kategori.value)
        self._butce_uyarisi(harcama)
        return harcama

    def sil(self, harcama_id: int) -> bool:
        return self.depo.sil(harcama_id)

    def filtrele(self, ay: str | None = None, kategori: str | Kategori | None = None,
                 min_tutar: float | None = None) -> list[Harcama]:
        """ay: 'YYYY-MM' biçiminde."""
        if isinstance(kategori, str):
            kategori = Kategori.bul(kategori)
        return [
            h for h in self.depo.tumu()
            if (ay is None or h.tarih.isoformat().startswith(ay))
            and (kategori is None or h.kategori == kategori)
            and (min_tutar is None or h.tutar >= min_tutar)
        ]

    # ---------- Raporlar ----------
    @staticmethod
    def toplam(harcamalar: list[Harcama]) -> float:
        return round(sum(h.tutar for h in harcamalar), 2)

    def kategori_toplamlari(self, ay: str | None = None) -> dict[Kategori, float]:
        toplamlar: dict[Kategori, float] = defaultdict(float)
        for h in self.filtrele(ay=ay):
            toplamlar[h.kategori] += h.tutar
        return dict(sorted(((k, round(v, 2)) for k, v in toplamlar.items()),
                           key=lambda kv: kv[1], reverse=True))

    def aylik_toplamlar(self) -> dict[str, float]:
        toplamlar: dict[str, float] = defaultdict(float)
        for h in self.depo.tumu():
            toplamlar[h.tarih.strftime("%Y-%m")] += h.tutar
        return {ay: round(t, 2) for ay, t in sorted(toplamlar.items())}

    def en_buyuk_harcamalar(self, n: int = 5, ay: str | None = None) -> list[Harcama]:
        return sorted(self.filtrele(ay=ay), key=lambda h: h.tutar, reverse=True)[:n]

    # ---------- Bütçe ----------
    def butce_belirle(self, kategori: str | Kategori, limit: float) -> None:
        if limit <= 0:
            raise ValueError("Bütçe limiti pozitif olmalıdır")
        if isinstance(kategori, str):
            kategori = Kategori.bul(kategori)
        self.butceler[kategori] = limit

    def butce_durumu(self, ay: str | None = None) -> list[ButceDurumu]:
        ay = ay or date.today().strftime("%Y-%m")
        toplamlar = self.kategori_toplamlari(ay)
        return [ButceDurumu(k, limit, toplamlar.get(k, 0.0)) for k, limit in self.butceler.items()]

    def _butce_uyarisi(self, harcama: Harcama) -> None:
        if harcama.kategori not in self.butceler:
            return
        ay = harcama.tarih.strftime("%Y-%m")
        for durum in self.butce_durumu(ay):
            if durum.kategori == harcama.kategori and durum.yuzde >= 80:
                logger.warning("%s bütçesinin %%%.0f'i kullanıldı (%.2f / %.2f TL)",
                               durum.kategori.value, durum.yuzde, durum.harcanan, durum.limit)

    # ---------- Dışa aktarma ----------
    def csv_aktar(self, hedef: Path, ay: str | None = None) -> int:
        harcamalar = self.filtrele(ay=ay)
        with open(hedef, "w", newline="", encoding="utf-8-sig") as f:  # -sig: Excel uyumu
            yazici = csv.DictWriter(f, fieldnames=["id", "tarih", "kategori", "tutar", "aciklama"])
            yazici.writeheader()
            for h in harcamalar:
                yazici.writerow({k: v for k, v in h.to_dict().items()})
        return len(harcamalar)
