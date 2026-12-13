"""
🛠️ Dünya 17 Projesi: Delil Tarayıcı 🕵️🔍

Dedektif Pito'nun aracı: Türkiye'ye özgü izleri tanır ve doğrular.
⚠️ Eğitim amaçlıdır. Gerçek kişilerin verilerini izinsiz toplamak yasalara (KVKK) aykırıdır.

Kullanım:
    python delil_tarayici.py eposta ali@ornek.com
    python delil_tarayici.py telefon "0532 123 45 67"
    python delil_tarayici.py tckn 10000000146
    python delil_tarayici.py iban "TR33 0006 1005 1978 6457 8413 26"
    python delil_tarayici.py url https://github.com
    python delil_tarayici.py cikar metin.txt          # dosyadaki tüm verileri bulur
    echo "bana ali@x.com adresinden yaz" | python delil_tarayici.py cikar -
    python delil_tarayici.py --help

Bu dünyada öğrendiklerin: re, logging, argparse (alt komutlar), sys.exit, fonksiyonlar
"""
import argparse
import logging
import re
import sys
from pathlib import Path

logger = logging.getLogger("dedektif")

EPOSTA_DESENI = re.compile(r"[\w.+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
TELEFON_DESENI = re.compile(r"(?:\+90|0)?\s*\(?5\d{2}\)?[\s-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}")
URL_DESENI = re.compile(r"https?://[\w.-]+\.[a-z]{2,}(?:[/?#][^\s]*)?", re.IGNORECASE)
IBAN_DESENI = re.compile(r"TR\d{2}(?:\s?\d{4}){5}\s?\d{2}")
TCKN_DESENI = re.compile(r"\b[1-9]\d{10}\b")


# ---------------- Doğrulama fonksiyonları ----------------
def eposta_gecerli_mi(eposta: str) -> bool:
    return EPOSTA_DESENI.fullmatch(eposta.strip()) is not None


def telefon_normalize(telefon: str) -> str | None:
    """Geçerli bir cep telefonunu '05XX XXX XX XX' biçimine çevirir; değilse None."""
    if not TELEFON_DESENI.fullmatch(telefon.strip()):
        return None
    rakamlar = re.sub(r"\D", "", telefon)[-10:]
    return f"0{rakamlar[:3]} {rakamlar[3:6]} {rakamlar[6:8]} {rakamlar[8:]}"


def tckn_gecerli_mi(tckn: str) -> bool:
    """TC Kimlik No algoritmik kontrolü."""
    if not re.fullmatch(r"[1-9]\d{10}", tckn):
        return False
    d = [int(c) for c in tckn]
    tekler = sum(d[0:9:2])
    ciftler = sum(d[1:8:2])
    if (tekler * 7 - ciftler) % 10 != d[9]:
        return False
    return sum(d[:10]) % 10 == d[10]


def iban_gecerli_mi(iban: str) -> bool:
    """TR IBAN için uzunluk ve MOD-97 kontrolü."""
    iban = iban.replace(" ", "").upper()
    if not re.fullmatch(r"TR\d{24}", iban):
        return False
    yeniden = iban[4:] + iban[:4]
    sayisal = "".join(str(int(c, 36)) for c in yeniden)  # T->29, R->27
    return int(sayisal) % 97 == 1


def url_gecerli_mi(url: str) -> bool:
    return URL_DESENI.fullmatch(url.strip()) is not None


DOGRULAYICILAR = {
    "eposta": eposta_gecerli_mi,
    "telefon": lambda t: telefon_normalize(t) is not None,
    "tckn": tckn_gecerli_mi,
    "iban": iban_gecerli_mi,
    "url": url_gecerli_mi,
}


# ---------------- Metinden veri çıkarma ----------------
def verileri_cikar(metin: str) -> dict[str, list[str]]:
    sonuc = {
        "eposta": EPOSTA_DESENI.findall(metin),
        "telefon": [telefon_normalize(t) for t in TELEFON_DESENI.findall(metin)],
        "url": URL_DESENI.findall(metin),
        "iban": [i for i in IBAN_DESENI.findall(metin) if iban_gecerli_mi(i)],
        "tckn": [t for t in TCKN_DESENI.findall(metin) if tckn_gecerli_mi(t)],
    }
    for tur, liste in sonuc.items():
        logger.debug("%s: %d eşleşme", tur, len(liste))
    return {tur: liste for tur, liste in sonuc.items() if liste}


# ---------------- CLI ----------------
def arguman_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="🕵️ Dedektif Pito'nun delil tarayıcısı: e-posta, telefon, TCKN, IBAN, URL",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Ayrıntılı log çıktısı")
    alt = parser.add_subparsers(dest="komut", required=True)

    for tur in DOGRULAYICILAR:
        p = alt.add_parser(tur, help=f"{tur} doğrula")
        p.add_argument("deger", nargs="+", help="Doğrulanacak değer(ler)")

    p = alt.add_parser("cikar", help="Bir dosyadaki tüm verileri bul ('-' = standart girdi)")
    p.add_argument("dosya")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = arguman_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

    if args.komut == "cikar":
        if args.dosya == "-":
            metin = sys.stdin.read()
        else:
            yol = Path(args.dosya)
            if not yol.exists():
                logger.error("Dosya bulunamadı: %s", yol)
                return 2
            metin = yol.read_text(encoding="utf-8")
        logger.info("%d karakter okundu", len(metin))
        bulunanlar = verileri_cikar(metin)
        if not bulunanlar:
            print("🕵️ Hiç iz bulunamadı. Bu dosya temiz.")
        else:
            print(f"🕵️ Dedektif Pito {sum(map(len, bulunanlar.values()))} delil buldu:\n")
        for tur, liste in bulunanlar.items():
            print(f"{tur.upper()} ({len(liste)}):")
            for oge in liste:
                print(f"  - {oge}")
        return 0

    dogrula = DOGRULAYICILAR[args.komut]
    hepsi_gecerli = True
    for deger in args.deger:
        gecerli = dogrula(deger)
        hepsi_gecerli &= gecerli
        print(f"{'✅' if gecerli else '❌'} {deger}")
    return 0 if hepsi_gecerli else 1  # Çıkış kodu: betiklerde (bash) kullanılabilir


if __name__ == "__main__":
    sys.exit(main())
