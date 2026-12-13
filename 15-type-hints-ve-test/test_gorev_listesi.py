"""gorev_listesi.py için pytest testleri.  Çalıştırma: pytest -v"""
from datetime import date

import pytest

from gorev_listesi import GorevBulunamadi, GorevListesi, Oncelik


# ---------- Fixture'lar ----------
@pytest.fixture
def liste() -> GorevListesi:
    """Her test için boş, bellekte çalışan bir liste."""
    return GorevListesi()


@pytest.fixture
def dolu_liste(liste: GorevListesi) -> GorevListesi:
    liste.ekle("Düşük iş", Oncelik.DUSUK)
    liste.ekle("Acil iş", Oncelik.YUKSEK, etiketler=["iş"])
    liste.ekle("Normal iş", etiketler=["iş", "ev"])
    return liste


# ---------- Ekleme ----------
def test_gorev_eklenir(liste):
    gorev = liste.ekle("Kitap oku")
    assert gorev.id == 1
    assert gorev.baslik == "Kitap oku"
    assert gorev.oncelik == Oncelik.ORTA
    assert len(liste) == 1


def test_idler_artarak_verilir(liste):
    ids = [liste.ekle(f"Görev {i}").id for i in range(3)]
    assert ids == [1, 2, 3]


def test_baslik_bosluklari_temizlenir(liste):
    assert liste.ekle("   Spor yap  ").baslik == "Spor yap"


@pytest.mark.parametrize("baslik", ["", "   ", "\t\n"])
def test_bos_baslik_hata_verir(liste, baslik):
    with pytest.raises(ValueError, match="boş olamaz"):
        liste.ekle(baslik)


@pytest.mark.parametrize("tarih", ["13-12-2026", "2026/12/13", "yarın"])
def test_gecersiz_tarih_hata_verir(liste, tarih):
    with pytest.raises(ValueError):
        liste.ekle("Görev", son_tarih=tarih)


# ---------- Tamamlama / silme ----------
def test_tamamla(dolu_liste):
    dolu_liste.tamamla(2)
    assert dolu_liste.getir(2).tamamlandi is True


def test_olmayan_gorevi_tamamlamak_hata_verir(liste):
    with pytest.raises(GorevBulunamadi):
        liste.tamamla(99)


def test_sil(dolu_liste):
    dolu_liste.sil(1)
    assert len(dolu_liste) == 2
    with pytest.raises(GorevBulunamadi):
        dolu_liste.getir(1)


# ---------- Listeleme ----------
def test_listeleme_oncelige_gore_siralanir(dolu_liste):
    basliklar = [g.baslik for g in dolu_liste.listele()]
    assert basliklar == ["Acil iş", "Normal iş", "Düşük iş"]


def test_tamamlananlar_sona_gider(dolu_liste):
    dolu_liste.tamamla(2)
    assert dolu_liste.listele()[-1].id == 2


def test_sadece_bekleyenler(dolu_liste):
    dolu_liste.tamamla(1)
    assert all(not g.tamamlandi for g in dolu_liste.listele(sadece_bekleyen=True))


def test_etikete_gore_filtre(dolu_liste):
    assert {g.id for g in dolu_liste.listele(etiket="iş")} == {2, 3}
    assert [g.id for g in dolu_liste.listele(etiket="ev")] == [3]


# ---------- Gecikme ve ilerleme ----------
def test_geciken_gorevler(liste):
    liste.ekle("Geçmiş", son_tarih="2026-01-01")
    liste.ekle("Gelecek", son_tarih="2026-12-31")
    liste.ekle("Tarihsiz")
    gecikenler = liste.gecikenler(bugun=date(2026, 6, 1))
    assert [g.baslik for g in gecikenler] == ["Geçmiş"]


def test_tamamlanan_gorev_gecikmis_sayilmaz(liste):
    gorev = liste.ekle("Eski", son_tarih="2020-01-01")
    liste.tamamla(gorev.id)
    assert liste.gecikenler() == []


@pytest.mark.parametrize("biten, beklenen", [(0, 0.0), (1, 33.3), (3, 100.0)])
def test_ilerleme(dolu_liste, biten, beklenen):
    for gorev_id in range(1, biten + 1):
        dolu_liste.tamamla(gorev_id)
    assert dolu_liste.ilerleme() == beklenen


def test_bos_listede_ilerleme_sifir(liste):
    assert liste.ilerleme() == 0.0


# ---------- Kalıcılık (tmp_path hazır fixture'ı ile) ----------
def test_kaydet_ve_yukle(tmp_path):
    dosya = tmp_path / "gorevler.json"
    liste1 = GorevListesi(dosya)
    liste1.ekle("Kalıcı görev", Oncelik.YUKSEK, "2027-01-01", ["test"])
    liste1.tamamla(1)

    liste2 = GorevListesi(dosya)
    gorev = liste2.getir(1)
    assert gorev.baslik == "Kalıcı görev"
    assert gorev.oncelik == Oncelik.YUKSEK
    assert gorev.tamamlandi
    assert gorev.etiketler == ["test"]
    assert liste2.ekle("Yeni").id == 2  # id sayacı da devam eder
