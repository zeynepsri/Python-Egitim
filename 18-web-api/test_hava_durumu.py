"""hava_durumu.py testleri - gerçek ağ isteği ATMADAN, mock ile.

unittest.mock.Mock, istediğimiz gibi davranan sahte nesneler oluşturur.
Böylece API'nin döndüreceği yanıtı biz belirleriz.
"""
from unittest.mock import Mock

import pytest
import requests

from hava_durumu import (
    GEOCODING_URL,
    HavaDurumuHatasi,
    HavaDurumuIstemcisi,
    Konum,
    kod_aciklama,
    main,
)

GEOCODING_YANITI = {
    "results": [{"name": "İstanbul", "country": "Türkiye", "latitude": 41.01, "longitude": 28.95}]
}
TAHMIN_YANITI = {
    "current": {
        "temperature_2m": 12.3, "apparent_temperature": 10.1,
        "relative_humidity_2m": 70, "wind_speed_10m": 15.2, "weather_code": 2,
    },
    "daily": {
        "time": ["2026-12-14", "2026-12-15"],
        "temperature_2m_max": [13.0, 14.5],
        "temperature_2m_min": [7.0, 8.1],
        "precipitation_probability_max": [10, None],
        "weather_code": [1, 61],
    },
}


def sahte_yanit(json_veri=None, durum=200):
    yanit = Mock()
    yanit.json.return_value = json_veri
    if durum >= 400:
        hata = requests.exceptions.HTTPError(response=Mock(status_code=durum))
        yanit.raise_for_status.side_effect = hata
    return yanit


@pytest.fixture
def session():
    s = Mock(spec=requests.Session)
    s.headers = {}
    return s


def test_konum_bul(session):
    session.get.return_value = sahte_yanit(GEOCODING_YANITI)
    konum = HavaDurumuIstemcisi(session).konum_bul("istanbul")

    assert konum == Konum("İstanbul", "Türkiye", 41.01, 28.95)
    url = session.get.call_args.args[0]
    params = session.get.call_args.kwargs["params"]
    assert url == GEOCODING_URL
    assert params["name"] == "istanbul"


def test_bulunamayan_sehir(session):
    session.get.return_value = sahte_yanit({})  # API sonuç yoksa 'results' döndürmez
    with pytest.raises(HavaDurumuHatasi, match="bulunamadı"):
        HavaDurumuIstemcisi(session).konum_bul("Xyzabc")


def test_tahmin_ayristirma(session):
    session.get.return_value = sahte_yanit(TAHMIN_YANITI)
    anlik, gunler = HavaDurumuIstemcisi(session).tahmin_getir(Konum("A", "B", 1, 2), gun=2)

    assert anlik.sicaklik == 12.3
    assert anlik.nem == 70
    assert len(gunler) == 2
    assert gunler[1].en_yuksek == 14.5
    assert gunler[1].yagis_olasiligi == 0  # None -> 0


@pytest.mark.parametrize("istisna, mesaj", [
    (requests.exceptions.Timeout, "zamanında"),
    (requests.exceptions.ConnectionError, "bağlantı"),
])
def test_ag_hatalari(session, istisna, mesaj):
    session.get.side_effect = istisna()
    with pytest.raises(HavaDurumuHatasi, match=mesaj):
        HavaDurumuIstemcisi(session).konum_bul("Ankara")


def test_http_hatasi(session):
    session.get.return_value = sahte_yanit(durum=500)
    with pytest.raises(HavaDurumuHatasi, match="HTTP 500"):
        HavaDurumuIstemcisi(session).konum_bul("Ankara")


def test_kod_aciklama():
    assert "Açık" in kod_aciklama(0)
    assert "Bilinmiyor" in kod_aciklama(12345)


def test_demo_modu(capsys):
    assert main(["--demo"]) == 0
    assert "İstanbul" in capsys.readouterr().out
