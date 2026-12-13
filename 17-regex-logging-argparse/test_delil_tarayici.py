"""delil_tarayici.py testleri: Kemal Bey'in titiz kontrolleri. Çalıştırma: pytest -v"""
import pytest

from delil_tarayici import (
    eposta_gecerli_mi,
    iban_gecerli_mi,
    main,
    tckn_gecerli_mi,
    telefon_normalize,
    url_gecerli_mi,
    verileri_cikar,
)


@pytest.mark.parametrize("eposta, beklenen", [
    ("ali@ornek.com", True),
    ("ali.veli+test@sirket.com.tr", True),
    ("ali@ornek", False),
    ("ali.ornek.com", False),
    ("@ornek.com", False),
    ("ali@@ornek.com", False),
])
def test_eposta(eposta, beklenen):
    assert eposta_gecerli_mi(eposta) is beklenen


@pytest.mark.parametrize("girdi, beklenen", [
    ("05321234567", "0532 123 45 67"),
    ("0532 123 45 67", "0532 123 45 67"),
    ("+90 (532) 123-45-67", "0532 123 45 67"),
    ("5321234567", "0532 123 45 67"),
    ("0212 123 45 67", None),   # sabit hat
    ("0532 123 45", None),      # eksik hane
])
def test_telefon_normalize(girdi, beklenen):
    assert telefon_normalize(girdi) == beklenen


@pytest.mark.parametrize("tckn, beklenen", [
    ("10000000146", True),
    ("10000000147", False),   # son hane yanlış
    ("01234567890", False),   # 0 ile başlayamaz
    ("1234567890", False),    # 10 hane
    ("1000000014a", False),
])
def test_tckn(tckn, beklenen):
    assert tckn_gecerli_mi(tckn) is beklenen


@pytest.mark.parametrize("iban, beklenen", [
    ("TR330006100519786457841326", True),
    ("TR33 0006 1005 1978 6457 8413 26", True),
    ("TR340006100519786457841326", False),   # kontrol hanesi yanlış
    ("DE89370400440532013000", False),        # TR değil
    ("TR33000610051978645784132", False),     # eksik hane
])
def test_iban(iban, beklenen):
    assert iban_gecerli_mi(iban) is beklenen


@pytest.mark.parametrize("url, beklenen", [
    ("https://github.com", True),
    ("http://ornek.com.tr/sayfa?id=5", True),
    ("ftp://ornek.com", False),
    ("github.com", False),
])
def test_url(url, beklenen):
    assert url_gecerli_mi(url) is beklenen


def test_verileri_cikar():
    metin = (
        "Bize destek@ornek.com adresinden veya 0532 123 45 67 numarasından ulaşın. "
        "Site: https://ornek.com - IBAN: TR33 0006 1005 1978 6457 8413 26"
    )
    sonuc = verileri_cikar(metin)
    assert sonuc["eposta"] == ["destek@ornek.com"]
    assert sonuc["telefon"] == ["0532 123 45 67"]
    assert sonuc["url"] == ["https://ornek.com"]
    assert len(sonuc["iban"]) == 1
    assert "tckn" not in sonuc


def test_cli_cikis_kodlari(capsys):
    assert main(["eposta", "ali@ornek.com"]) == 0
    assert main(["eposta", "ali@ornek.com", "gecersiz"]) == 1
    cikti = capsys.readouterr().out
    assert "✅ ali@ornek.com" in cikti
    assert "❌ gecersiz" in cikti


def test_cli_dosyadan_cikar(tmp_path, capsys):
    dosya = tmp_path / "metin.txt"
    dosya.write_text("İletişim: ayse@test.org", encoding="utf-8")
    assert main(["cikar", str(dosya)]) == 0
    assert "ayse@test.org" in capsys.readouterr().out


def test_cli_olmayan_dosya():
    assert main(["cikar", "yok_boyle_bir_dosya.txt"]) == 2
