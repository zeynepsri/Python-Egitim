"""Depo katmanı ve CLI testleri.

Aynı testler parametrize edilmiş bir fixture ile TÜM depo türleri için çalışır.
Bu, Depo arayüzüne uyan her sınıfın aynı davrandığını garanti eder.
"""
import pytest

from harcama_takip.cli import main
from harcama_takip.depo import BellekDepo, JsonDepo, SqliteDepo
from harcama_takip.modeller import Harcama


@pytest.fixture(params=["bellek", "json", "sqlite"])
def depo(request, tmp_path):
    if request.param == "bellek":
        yield BellekDepo()
    elif request.param == "json":
        yield JsonDepo(tmp_path / "veri.json")
    else:
        d = SqliteDepo(tmp_path / "veri.db")
        yield d
        d.kapat()


def test_ekle_ve_listele(depo):
    depo.ekle(Harcama(10, "market", "a", "2026-12-01"))
    depo.ekle(Harcama(20, "kira", "b", "2026-12-02"))
    kayitlar = list(depo.tumu())
    assert [h.tutar for h in kayitlar] == [10, 20]
    assert [h.id for h in kayitlar] == [1, 2]


def test_sil(depo):
    h = depo.ekle(Harcama(10, "market"))
    assert depo.sil(h.id) is True
    assert depo.sil(h.id) is False
    assert list(depo.tumu()) == []


@pytest.mark.parametrize("sinif, dosya", [(JsonDepo, "v.json"), (SqliteDepo, "v.db")])
def test_veriler_kalici(tmp_path, sinif, dosya):
    yol = tmp_path / dosya
    ilk = sinif(yol)
    ilk.ekle(Harcama(99.9, "sağlık", "Eczane", "2026-12-13"))
    if hasattr(ilk, "kapat"):
        ilk.kapat()

    ikinci = sinif(yol)
    kayitlar = list(ikinci.tumu())
    assert len(kayitlar) == 1
    assert kayitlar[0].aciklama == "Eczane"
    assert ikinci.ekle(Harcama(1, "diğer")).id == 2


# ---------- CLI (uçtan uca) ----------
@pytest.mark.parametrize("depo_turu", ["json", "sqlite"])
def test_cli_akisi(tmp_path, capsys, depo_turu):
    ortak = ["--depo", depo_turu, "--klasor", str(tmp_path)]

    assert main(ortak + ["ekle", "150", "market", "Meyve", "--tarih", "2026-12-01"]) == 0
    assert main(ortak + ["ekle", "40", "ulaşım", "--tarih", "2026-12-02"]) == 0
    assert main(ortak + ["listele", "--ay", "2026-12"]) == 0
    cikti = capsys.readouterr().out
    assert "Meyve" in cikti and "190.00" in cikti

    assert main(ortak + ["rapor", "--ay", "2026-12"]) == 0
    assert "market" in capsys.readouterr().out

    assert main(ortak + ["ekle", "10", "bilinmeyen"]) == 1
    assert "Geçersiz kategori" in capsys.readouterr().out

    csv_yolu = tmp_path / "cikti.csv"
    assert main(ortak + ["disa-aktar", str(csv_yolu)]) == 0
    assert csv_yolu.exists()


def test_cli_butce(tmp_path, capsys):
    ortak = ["--klasor", str(tmp_path)]
    main(ortak + ["butce", "market", "500"])
    main(ortak + ["ekle", "450", "market"])
    main(ortak + ["butce"])
    cikti = capsys.readouterr().out
    assert "🟡" in cikti and "450.00 / 500.00" in cikti
