"""🚘 Filo: kiralama işlemleri ve kayıt."""
import json
from pathlib import Path

from araclar import Arac, Karavan, Motosiklet, Musteri, Otomobil, aractan_olustur


class KiralamaHatasi(Exception):
    pass


class Filo:
    def __init__(self, dosya: Path):
        self.dosya = dosya
        self.araclar: dict[str, Arac] = {}
        self.kasa = 0.0
        self._yukle()

    # ---------- Sihirli metotlar ----------
    def __len__(self):
        return len(self.araclar)

    def __iter__(self):
        return iter(self.araclar.values())

    def __contains__(self, plaka):
        return plaka in self.araclar

    def __getitem__(self, plaka):
        try:
            return self.araclar[plaka]
        except KeyError:
            raise KiralamaHatasi(f"{plaka} plakalı araç yok") from None

    # ---------- İşlemler ----------
    def musaitler(self, tur=None):
        return [a for a in self if a.musait_mi and (tur is None or isinstance(a, tur))]

    def teklif(self, plaka, gun):
        """Kiralamadan önce fiyat teklifi: (kira, depozito)."""
        arac = self[plaka]
        return arac.kira_hesapla(gun), arac.depozito()

    def kirala(self, plaka, musteri: Musteri, gun):
        arac = self[plaka]
        if not arac.musait_mi:
            raise KiralamaHatasi(f"{plaka} şu anda kirada")
        if not musteri.surebilir_mi(arac):
            raise KiralamaHatasi(
                f"Bu araç için {arac.gerekli_ehliyet} ehliyeti gerekli. "
                f"Sizin ehliyetleriniz: {', '.join(sorted(musteri.ehliyetler)) or 'yok'}"
            )
        tutar = arac.kira_hesapla(gun)      # Karavan < 3 gün ise ValueError fırlatır
        arac.kiralayan = musteri.ad
        self.kasa += tutar
        self._kaydet()
        return tutar

    def iade_al(self, plaka, guncel_km):
        arac = self[plaka]
        if arac.musait_mi:
            raise KiralamaHatasi(f"{plaka} zaten otoparkta")
        yapilan = guncel_km - arac.km
        arac.km = guncel_km                 # property: geri sarılmışsa ValueError
        arac.kiralayan = None
        self._kaydet()
        return yapilan

    # ---------- Kayıt ----------
    def _kaydet(self):
        veri = {"kasa": self.kasa, "araclar": [a.to_dict() for a in self]}
        self.dosya.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")

    def _yukle(self):
        if not self.dosya.exists():
            self._ornek_filo()
            return
        veri = json.loads(self.dosya.read_text(encoding="utf-8"))
        self.kasa = veri["kasa"]
        for kayit in veri["araclar"]:
            arac = aractan_olustur(kayit)
            self.araclar[arac.plaka] = arac

    def _ornek_filo(self):
        for arac in [
            Otomobil("34 PTO 001", "Fiat", "Egea", "ekonomi", km=42_000),
            Otomobil("34 PTO 002", "Togg", "T10X", "konfor", km=8_500),
            Otomobil("06 PTO 003", "Mercedes", "E200", "lüks", km=15_200),
            Motosiklet("35 PTO 004", "Honda", "PCX", 125, km=12_000),
            Motosiklet("35 PTO 005", "Yamaha", "MT-07", 689, km=5_400),
            Karavan("16 PTO 006", "Fiat", "Ducato", yatak=4, km=61_000),
        ]:
            self.araclar[arac.plaka] = arac
        self._kaydet()
