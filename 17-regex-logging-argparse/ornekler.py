"""🔍 Dünya 17: Dedektif Pito (Regex, Logging, argparse)"""

print("🕵️ PİTO · ÖZEL DEDEKTİF\n")
import argparse
import logging
import re

# =================== REGEX ===================
metin = """Dosya no: #1453 (13.12.2026), #1071 (29.10.2026).
Şüpheli yazışmalar: destek@ornek.com, ali.veli@sirket.com.tr
Tel: 0532 123 45 67 veya +90 (555) 987-6543"""

ifade = "Şüpheli 0532 123 45 67 numarasını aradı, sonra 05559876543'ü."
print("📞 Telefon izleri:", re.findall(r"05\d{2}\s?\d{3}\s?\d{2}\s?\d{2}", ifade))
print("🕶️ Sansürlü kart:", re.sub(r"\d{4} \d{4} \d{4} (\d{4})", r"**** **** **** \1", "Kart: 1234 5678 9012 3456"))
print("🔤 'kedi' kelimesi (\\b ile):", re.findall(r"\bkedi\b", "kedi kediler sokakkedisi kedi"))
print("Sayılar:", re.findall(r"\d+", "3 elma, 12 armut, 150 kiraz"))
print("Dosya no:", re.findall(r"#(\d+)", metin))
print("E-postalar:", re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", metin))

# İsimli gruplar
tarih_deseni = re.compile(r"(?P<gun>\d{2})\.(?P<ay>\d{2})\.(?P<yil>\d{4})")
for m in tarih_deseni.finditer(metin):
    print("Tarih:", m.group(0), "->", m.groupdict())

# Tarih formatını değiştirme (gruplara \g<isim> ile atıf)
print(tarih_deseni.sub(r"\g<yil>-\g<ay>-\g<gun>", "Teslim: 13.12.2026"))

# Temizleme ve bölme
print(re.sub(r"\s+", " ", "çok     fazla    boşluk   var"))
print(re.split(r"[,;|]\s*", "elma, armut;muz|kiraz"))

# fullmatch ile doğrulama
for posta_kodu in ["34000", "3400", "34a00"]:
    print(posta_kodu, "geçerli posta kodu mu?", bool(re.fullmatch(r"\d{5}", posta_kodu)))


# Güçlü şifre kontrolü (lookahead ile)
def guclu_mu(sifre):
    desen = r"(?=.*[A-Z])(?=.*[a-z])(?=.*\d).{8,}"
    return bool(re.fullmatch(desen, sifre))


for s in ["abc", "abcdefgh", "Abcdefg1"]:
    print(f"{s!r:<12} güçlü mü? {guclu_mu(s)}")

# =================== LOGGING ===================
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("dedektif")

logger.debug("Şüphelinin ayakkabı numarası: %d", 43)
logger.info("Olay yerine varıldı")
logger.warning("Kapı kilidi kurcalanmış")
try:
    1 / 0
except ZeroDivisionError:
    logger.exception("Kanıt hesaplanırken hata oluştu")

# Seviyeyi yükseltince DEBUG ve INFO kayıtları görünmez
logger.setLevel(logging.WARNING)
logger.info("Bu satır görünmeyecek")
logger.critical("Şüpheli kaçtı! (bu satır görünecek)")

# =================== ARGPARSE ===================
parser = argparse.ArgumentParser(prog="hesap", description="Basit hesap makinesi")
parser.add_argument("a", type=float, help="Birinci sayı")
parser.add_argument("b", type=float, help="İkinci sayı")
parser.add_argument("--islem", choices=["topla", "carp", "bol"], default="topla")
parser.add_argument("-v", "--verbose", action="store_true", help="Ayrıntılı çıktı")

# Normalde parser.parse_args() terminalden okur. Burada örnek liste veriyoruz:
for arguman_listesi in (["3", "5"], ["3", "5", "--islem", "carp", "-v"]):
    args = parser.parse_args(arguman_listesi)
    islemler = {"topla": args.a + args.b, "carp": args.a * args.b, "bol": args.a / args.b}
    sonuc = islemler[args.islem]
    print(f"{args.islem}({args.a}, {args.b}) = {sonuc}" if args.verbose else sonuc)

print("\n--- Otomatik oluşturulan yardım metni ---")
parser.print_help()
