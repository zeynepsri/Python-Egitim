"""Veri saklama katmanı (Repository deseni).

Servis katmanı yalnızca `Depo` arayüzünü bilir. Böylece verinin JSON'da mı,
SQLite'ta mı yoksa bellekte mi tutulduğu değiştirilebilir; geri kalan kod etkilenmez.
"""
from __future__ import annotations

import json
import logging
import sqlite3
from abc import ABC, abstractmethod
from collections.abc import Iterator
from pathlib import Path

from .modeller import Harcama

logger = logging.getLogger(__name__)


class Depo(ABC):
    @abstractmethod
    def ekle(self, harcama: Harcama) -> Harcama: ...

    @abstractmethod
    def sil(self, harcama_id: int) -> bool: ...

    @abstractmethod
    def tumu(self) -> Iterator[Harcama]: ...


class BellekDepo(Depo):
    """Testler için: veriyi sadece bellekte tutar."""

    def __init__(self) -> None:
        self._veri: dict[int, Harcama] = {}
        self._sonraki_id = 1

    def ekle(self, harcama: Harcama) -> Harcama:
        harcama.id = self._sonraki_id
        self._veri[harcama.id] = harcama
        self._sonraki_id += 1
        return harcama

    def sil(self, harcama_id: int) -> bool:
        return self._veri.pop(harcama_id, None) is not None

    def tumu(self) -> Iterator[Harcama]:
        yield from self._veri.values()


class JsonDepo(BellekDepo):
    """Bellek deposunu genişletir: her değişiklikte JSON dosyasına yazar."""

    def __init__(self, dosya: Path) -> None:
        super().__init__()
        self.dosya = dosya
        if dosya.exists():
            for kayit in json.loads(dosya.read_text(encoding="utf-8")):
                h = Harcama.from_dict(kayit)
                self._veri[h.id] = h
            self._sonraki_id = max(self._veri, default=0) + 1
            logger.debug("%d kayıt %s dosyasından yüklendi", len(self._veri), dosya)

    def _yaz(self) -> None:
        veri = [h.to_dict() for h in self._veri.values()]
        self.dosya.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")

    def ekle(self, harcama: Harcama) -> Harcama:
        sonuc = super().ekle(harcama)
        self._yaz()
        return sonuc

    def sil(self, harcama_id: int) -> bool:
        silindi = super().sil(harcama_id)
        if silindi:
            self._yaz()
        return silindi


class SqliteDepo(Depo):
    """SQLite veritabanı: Python ile birlikte gelir, kurulum gerektirmez."""

    def __init__(self, dosya: Path | str) -> None:
        self.baglanti = sqlite3.connect(dosya)
        self.baglanti.row_factory = sqlite3.Row  # Satırlara sözlük gibi erişim
        self.baglanti.execute("""
            CREATE TABLE IF NOT EXISTS harcamalar (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                tutar     REAL    NOT NULL CHECK (tutar > 0),
                kategori  TEXT    NOT NULL,
                aciklama  TEXT    DEFAULT '',
                tarih     TEXT    NOT NULL
            )
        """)
        self.baglanti.commit()

    def ekle(self, harcama: Harcama) -> Harcama:
        # ⚠️ Değerleri ASLA f-string ile SQL'e gömme (SQL injection). '?' kullan.
        imlec = self.baglanti.execute(
            "INSERT INTO harcamalar (tutar, kategori, aciklama, tarih) VALUES (?, ?, ?, ?)",
            (harcama.tutar, harcama.kategori.value, harcama.aciklama, harcama.tarih.isoformat()),
        )
        self.baglanti.commit()
        harcama.id = imlec.lastrowid
        return harcama

    def sil(self, harcama_id: int) -> bool:
        imlec = self.baglanti.execute("DELETE FROM harcamalar WHERE id = ?", (harcama_id,))
        self.baglanti.commit()
        return imlec.rowcount > 0

    def tumu(self) -> Iterator[Harcama]:
        for satir in self.baglanti.execute("SELECT * FROM harcamalar ORDER BY tarih, id"):
            yield Harcama.from_dict(dict(satir))

    def kapat(self) -> None:
        self.baglanti.close()


def depo_olustur(tur: str, klasor: Path) -> Depo:
    klasor.mkdir(parents=True, exist_ok=True)
    if tur == "sqlite":
        return SqliteDepo(klasor / "harcamalar.db")
    return JsonDepo(klasor / "harcamalar.json")
