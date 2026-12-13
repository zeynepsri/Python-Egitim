"""
🛠️ Dünya 15 Projesi: Jürili Görev Listesi 👨‍🍳

Tip ipuçlarıyla yazılmış, JSON dosyasına kaydeden görev yönetimi modülü.
Testleri: test_gorev_listesi.py  →  pytest -v
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import date
from enum import Enum
from pathlib import Path


class Oncelik(str, Enum):
    DUSUK = "düşük"
    ORTA = "orta"
    YUKSEK = "yüksek"


class GorevBulunamadi(KeyError):
    pass


@dataclass
class Gorev:
    id: int
    baslik: str
    oncelik: Oncelik = Oncelik.ORTA
    son_tarih: str | None = None  # "YYYY-MM-DD"
    tamamlandi: bool = False
    etiketler: list[str] = field(default_factory=list)

    def gecikti_mi(self, bugun: date | None = None) -> bool:
        if self.tamamlandi or self.son_tarih is None:
            return False
        bugun = bugun or date.today()
        return date.fromisoformat(self.son_tarih) < bugun


class GorevListesi:
    def __init__(self, dosya: Path | None = None) -> None:
        self.dosya = dosya
        self._gorevler: dict[int, Gorev] = {}
        self._sonraki_id = 1
        if dosya and dosya.exists():
            self._yukle()

    def __len__(self) -> int:
        return len(self._gorevler)

    def ekle(
        self,
        baslik: str,
        oncelik: Oncelik = Oncelik.ORTA,
        son_tarih: str | None = None,
        etiketler: list[str] | None = None,
    ) -> Gorev:
        baslik = baslik.strip()
        if not baslik:
            raise ValueError("Görev başlığı boş olamaz")
        if son_tarih is not None:
            date.fromisoformat(son_tarih)  # Geçersiz formatta ValueError fırlatır
        gorev = Gorev(self._sonraki_id, baslik, oncelik, son_tarih, etiketler=etiketler or [])
        self._gorevler[gorev.id] = gorev
        self._sonraki_id += 1
        self._kaydet()
        return gorev

    def getir(self, gorev_id: int) -> Gorev:
        try:
            return self._gorevler[gorev_id]
        except KeyError:
            raise GorevBulunamadi(gorev_id) from None

    def tamamla(self, gorev_id: int) -> None:
        self.getir(gorev_id).tamamlandi = True
        self._kaydet()

    def sil(self, gorev_id: int) -> None:
        self.getir(gorev_id)
        del self._gorevler[gorev_id]
        self._kaydet()

    def listele(
        self,
        sadece_bekleyen: bool = False,
        etiket: str | None = None,
    ) -> list[Gorev]:
        sira = {Oncelik.YUKSEK: 0, Oncelik.ORTA: 1, Oncelik.DUSUK: 2}
        sonuc = [
            g for g in self._gorevler.values()
            if not (sadece_bekleyen and g.tamamlandi)
            and (etiket is None or etiket in g.etiketler)
        ]
        return sorted(sonuc, key=lambda g: (g.tamamlandi, sira[g.oncelik], g.id))

    def gecikenler(self, bugun: date | None = None) -> list[Gorev]:
        return [g for g in self._gorevler.values() if g.gecikti_mi(bugun)]

    def ilerleme(self) -> float:
        """Tamamlanan görevlerin yüzdesi (0-100)."""
        if not self._gorevler:
            return 0.0
        biten = sum(g.tamamlandi for g in self._gorevler.values())
        return round(biten / len(self._gorevler) * 100, 1)

    # --- Kalıcılık ---
    def _kaydet(self) -> None:
        if self.dosya is None:
            return
        veri = [asdict(g) for g in self._gorevler.values()]
        self.dosya.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")

    def _yukle(self) -> None:
        assert self.dosya is not None
        for kayit in json.loads(self.dosya.read_text(encoding="utf-8")):
            kayit["oncelik"] = Oncelik(kayit["oncelik"])
            gorev = Gorev(**kayit)
            self._gorevler[gorev.id] = gorev
        self._sonraki_id = max(self._gorevler, default=0) + 1


if __name__ == "__main__":
    liste = GorevListesi()
    liste.ekle("Python öğren", Oncelik.YUKSEK, etiketler=["eğitim"])
    liste.ekle("Market alışverişi", Oncelik.DUSUK, son_tarih="2020-01-01")
    liste.ekle("Portfolyo sitesini bitir", Oncelik.YUKSEK, etiketler=["kariyer"])
    liste.tamamla(1)

    for g in liste.listele():
        isaret = "✅" if g.tamamlandi else ("⏰" if g.gecikti_mi() else "⬜")
        print(f"{isaret} #{g.id} [{g.oncelik.value:^7}] {g.baslik}")
    print(f"İlerleme: %{liste.ilerleme()}")
