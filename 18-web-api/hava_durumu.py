"""
🛠️ Dünya 18 Projesi: Hava Durumu Postacısı ⛅📮

Open-Meteo'ya iki mektup yollar:
  1) "Bu şehir nerede?"     (geocoding API)
  2) "Orada hava nasıl?"    (forecast API)

Open-Meteo (https://open-meteo.com) API'si ile çalışır; API anahtarı gerektirmez.

Kullanım:
    python hava_durumu.py İstanbul
    python hava_durumu.py "New York" --gun 3
    python hava_durumu.py --demo          # İnternetsiz, örnek veriyle

Mimari:
    HavaDurumuIstemcisi  -> API ile konuşan katman (requests.Session)
    Konum, AnlikDurum, GunlukTahmin -> dataclass veri modelleri
    yazdir_*             -> sunum katmanı
Bu ayrım sayesinde API katmanı test edilebilir (bkz. test_hava_durumu.py).

Bu dünyada öğrendiklerin: requests, JSON, dataclass, hata yönetimi, argparse, type hints
"""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass

import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
TAHMIN_URL = "https://api.open-meteo.com/v1/forecast"

# WMO hava durumu kodları -> (açıklama, emoji)
HAVA_KODLARI = {
    0: ("Açık", "☀️"), 1: ("Çoğunlukla açık", "🌤️"), 2: ("Parçalı bulutlu", "⛅"),
    3: ("Kapalı", "☁️"), 45: ("Sisli", "🌫️"), 48: ("Kırağılı sis", "🌫️"),
    51: ("Hafif çisenti", "🌦️"), 53: ("Çisenti", "🌦️"), 55: ("Yoğun çisenti", "🌧️"),
    61: ("Hafif yağmur", "🌦️"), 63: ("Yağmur", "🌧️"), 65: ("Şiddetli yağmur", "🌧️"),
    71: ("Hafif kar", "🌨️"), 73: ("Kar", "❄️"), 75: ("Yoğun kar", "❄️"),
    80: ("Sağanak", "🌦️"), 81: ("Kuvvetli sağanak", "🌧️"), 82: ("Şiddetli sağanak", "⛈️"),
    95: ("Gök gürültülü fırtına", "⛈️"), 96: ("Dolu ile fırtına", "⛈️"), 99: ("Şiddetli dolu", "⛈️"),
}


def kod_aciklama(kod: int) -> str:
    aciklama, emoji = HAVA_KODLARI.get(kod, ("Bilinmiyor", "❔"))
    return f"{emoji} {aciklama}"


class HavaDurumuHatasi(Exception):
    pass


@dataclass
class Konum:
    ad: str
    ulke: str
    enlem: float
    boylam: float


@dataclass
class AnlikDurum:
    sicaklik: float
    hissedilen: float
    nem: int
    ruzgar: float
    kod: int


@dataclass
class GunlukTahmin:
    tarih: str
    en_yuksek: float
    en_dusuk: float
    yagis_olasiligi: int
    kod: int


class HavaDurumuIstemcisi:
    def __init__(self, session: requests.Session | None = None, timeout: float = 10):
        self.session = session or requests.Session()
        self.session.headers.update({"User-Agent": "pito-ile-python/1.0"})
        self.timeout = timeout

    def _get(self, url: str, params: dict) -> dict:
        try:
            yanit = self.session.get(url, params=params, timeout=self.timeout)
            yanit.raise_for_status()
            return yanit.json()
        except requests.exceptions.Timeout:
            raise HavaDurumuHatasi("Sunucu zamanında yanıt vermedi") from None
        except requests.exceptions.ConnectionError:
            raise HavaDurumuHatasi("İnternet bağlantısı kurulamadı") from None
        except requests.exceptions.HTTPError as h:
            raise HavaDurumuHatasi(f"API hatası: HTTP {h.response.status_code}") from None

    def konum_bul(self, sehir: str) -> Konum:
        veri = self._get(GEOCODING_URL, {"name": sehir, "count": 1, "language": "tr"})
        sonuclar = veri.get("results")
        if not sonuclar:
            raise HavaDurumuHatasi(f"'{sehir}' adında bir yer bulunamadı")
        s = sonuclar[0]
        return Konum(s["name"], s.get("country", ""), s["latitude"], s["longitude"])

    def tahmin_getir(self, konum: Konum, gun: int = 7) -> tuple[AnlikDurum, list[GunlukTahmin]]:
        veri = self._get(TAHMIN_URL, {
            "latitude": konum.enlem,
            "longitude": konum.boylam,
            "current": "temperature_2m,apparent_temperature,relative_humidity_2m,"
                       "wind_speed_10m,weather_code",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,"
                     "precipitation_probability_max",
            "timezone": "auto",
            "forecast_days": gun,
        })
        return self._anlik_ayristir(veri["current"]), self._gunluk_ayristir(veri["daily"])

    @staticmethod
    def _anlik_ayristir(c: dict) -> AnlikDurum:
        return AnlikDurum(
            sicaklik=c["temperature_2m"],
            hissedilen=c["apparent_temperature"],
            nem=c["relative_humidity_2m"],
            ruzgar=c["wind_speed_10m"],
            kod=c["weather_code"],
        )

    @staticmethod
    def _gunluk_ayristir(d: dict) -> list[GunlukTahmin]:
        return [
            GunlukTahmin(tarih, maks, mini, yagis or 0, kod)
            for tarih, maks, mini, yagis, kod in zip(
                d["time"], d["temperature_2m_max"], d["temperature_2m_min"],
                d["precipitation_probability_max"], d["weather_code"],
            )
        ]


# ---------------- Sunum ----------------
GUNLER = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]


def yazdir(konum: Konum, anlik: AnlikDurum, tahminler: list[GunlukTahmin]) -> None:
    from datetime import date

    print(f"\n📍 {konum.ad}, {konum.ulke}  ({konum.enlem:.2f}, {konum.boylam:.2f})")
    print("─" * 46)
    print(f"  {kod_aciklama(anlik.kod)}")
    print(f"  🌡️  {anlik.sicaklik:.1f}°C  (hissedilen {anlik.hissedilen:.1f}°C)")
    print(f"  💧 Nem: %{anlik.nem}   💨 Rüzgar: {anlik.ruzgar:.0f} km/s")
    print("─" * 46)
    for t in tahminler:
        gun = GUNLER[date.fromisoformat(t.tarih).weekday()]
        print(f"  {gun} {t.tarih[5:]}  {t.en_dusuk:5.1f}° / {t.en_yuksek:5.1f}°  "
              f"☔ %{t.yagis_olasiligi:<3} {kod_aciklama(t.kod)}")


def demo_veri() -> tuple[Konum, AnlikDurum, list[GunlukTahmin]]:
    konum = Konum("İstanbul", "Türkiye", 41.01, 28.95)
    anlik = AnlikDurum(9.4, 6.8, 81, 18.0, 61)
    tahminler = [
        GunlukTahmin("2026-12-14", 11.2, 6.1, 70, 63),
        GunlukTahmin("2026-12-15", 10.4, 5.0, 35, 3),
        GunlukTahmin("2026-12-16", 12.8, 6.9, 5, 1),
    ]
    return konum, anlik, tahminler


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Open-Meteo ile hava durumu")
    parser.add_argument("sehir", nargs="*", help="Şehir adı (ör. İstanbul)")
    parser.add_argument("--gun", type=int, default=7, choices=range(1, 17), metavar="1-16")
    parser.add_argument("--demo", action="store_true", help="İnternetsiz örnek veri göster")
    args = parser.parse_args(argv)

    if args.demo:
        yazdir(*demo_veri())
        return 0

    sehir = " ".join(args.sehir) or input("Şehir: ").strip()
    istemci = HavaDurumuIstemcisi()
    try:
        konum = istemci.konum_bul(sehir)
        anlik, tahminler = istemci.tahmin_getir(konum, args.gun)
    except HavaDurumuHatasi as hata:
        print(f"❌ {hata}")
        return 1
    yazdir(konum, anlik, tahminler)
    return 0


if __name__ == "__main__":
    sys.exit(main())
