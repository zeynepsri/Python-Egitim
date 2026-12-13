"""Model ve servis katmanı testleri."""
import csv
import logging
from datetime import date

import pytest

from harcama_takip.modeller import Harcama, Kategori


# ---------- Model ----------
class TestHarcama:
    def test_string_degerler_donusturulur(self):
        h = Harcama(10.456, "MARKET", tarih="2026-12-13")
        assert h.tutar == 10.46
        assert h.kategori is Kategori.MARKET
        assert h.tarih == date(2026, 12, 13)

    @pytest.mark.parametrize("tutar", [0, -5])
    def test_pozitif_olmayan_tutar(self, tutar):
        with pytest.raises(ValueError, match="pozitif"):
            Harcama(tutar, "market")

    def test_gecersiz_kategori(self):
        with pytest.raises(ValueError, match="Geçersiz kategori"):
            Harcama(10, "uzay yolculuğu")

    def test_dict_donusumu_geri_alinabilir(self):
        h = Harcama(42, Kategori.EGLENCE, "Konser", date(2026, 1, 1), id=7)
        assert Harcama.from_dict(h.to_dict()) == h


# ---------- Servis ----------
def test_ekleme_id_verir(servis):
    h1 = servis.ekle(50, "market")
    h2 = servis.ekle(20, "ulaşım")
    assert (h1.id, h2.id) == (1, 2)


def test_varsayilan_tarih_bugun(servis):
    assert servis.ekle(5, "diğer").tarih == date.today()


def test_sil(dolu_servis):
    assert dolu_servis.sil(1) is True
    assert dolu_servis.sil(1) is False
    assert len(dolu_servis.filtrele()) == 3


@pytest.mark.parametrize("filtre, beklenen_idler", [
    ({}, [1, 2, 3, 4]),
    ({"ay": "2026-12"}, [2, 3, 4]),
    ({"kategori": "market"}, [1, 2]),
    ({"ay": "2026-12", "kategori": "market"}, [2]),
    ({"min_tutar": 200}, [2, 3]),
])
def test_filtrele(dolu_servis, filtre, beklenen_idler):
    assert [h.id for h in dolu_servis.filtrele(**filtre)] == beklenen_idler


def test_kategori_toplamlari_buyukten_kucuge(dolu_servis):
    toplamlar = dolu_servis.kategori_toplamlari("2026-12")
    assert list(toplamlar) == [Kategori.KIRA, Kategori.MARKET, Kategori.ULASIM]
    assert toplamlar[Kategori.MARKET] == 250.5


def test_aylik_toplamlar(dolu_servis):
    assert dolu_servis.aylik_toplamlar() == {"2026-11": 100.0, "2026-12": 1330.5}


def test_en_buyuk_harcamalar(dolu_servis):
    assert [h.tutar for h in dolu_servis.en_buyuk_harcamalar(2)] == [1000, 250.5]


# ---------- Bütçe ----------
def test_butce_durumu(dolu_servis):
    dolu_servis.butce_belirle("market", 300)
    durum = dolu_servis.butce_durumu("2026-12")[0]
    assert durum.harcanan == 250.5
    assert durum.kalan == 49.5
    assert durum.yuzde == 83.5
    assert not durum.asildi_mi


def test_butce_asimi(dolu_servis):
    dolu_servis.butce_belirle("kira", 900)
    assert dolu_servis.butce_durumu("2026-12")[0].asildi_mi


def test_butce_uyarisi_loglanir(servis, caplog):
    servis.butce_belirle("eğlence", 100)
    with caplog.at_level(logging.WARNING):
        servis.ekle(85, "eğlence", tarih="2026-12-01")
    assert "bütçesinin" in caplog.text


def test_gecersiz_butce(servis):
    with pytest.raises(ValueError):
        servis.butce_belirle("market", 0)


# ---------- CSV ----------
def test_csv_aktar(dolu_servis, tmp_path):
    hedef = tmp_path / "rapor.csv"
    adet = dolu_servis.csv_aktar(hedef, ay="2026-12")
    assert adet == 3
    with open(hedef, encoding="utf-8-sig") as f:
        satirlar = list(csv.DictReader(f))
    assert satirlar[0]["kategori"] == "market"
    assert {s["id"] for s in satirlar} == {"2", "3", "4"}
