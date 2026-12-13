"""
🛠️ Dünya 08 Projesi: Pito Havayolları Check-in ✈️🎫

Adımlar:
  1) PNR kodu (6 karakter, harf+rakam)   → GecersizPNRHatasi
  2) Yolcu adı                           → ValueError
  3) Bagaj ağırlığı (sayı, 0-32 kg)      → BagajAsimiHatasi (ek ücret teklif edilir)
  4) Koltuk seçimi (12A gibi)            → KoltukDoluHatasi / GecersizKoltukHatasi
  5) Biniş kartı 🎫

Her adım hata alırsa kullanıcıdan tekrar istenir (3 hak).
Hak biterse check-in iptal olur ama "finally" ile kayıt her zaman kapanır.

Bu dünyada öğrendiklerin: try/except/else/finally, raise, özel hata sınıfları,
hata hiyerarşisi, doğrulama fonksiyonları
Demo PNR kodları: PITO42, AB12CD
"""
import random

BAGAJ_LIMITI = 23
MAX_BAGAJ = 32
EK_UCRET_KG = 150
SIRALAR = range(1, 21)          # 1-20. sıralar
HARFLER = "ABCDEF"
GECERLI_PNR = {"PITO42", "AB12CD"}


# ---------------- Arıza kodlarımız ----------------
class CheckinHatasi(Exception):
    """Tüm check-in hatalarının atası."""


class GecersizPNRHatasi(CheckinHatasi):
    pass


class BagajAsimiHatasi(CheckinHatasi):
    def __init__(self, fazla_kg):
        self.fazla_kg = fazla_kg
        super().__init__(f"Bagaj limiti {fazla_kg:.1f} kg aşıldı")


class GecersizKoltukHatasi(CheckinHatasi):
    pass


class KoltukDoluHatasi(CheckinHatasi):
    pass


# ---------------- Doğrulama fonksiyonları ----------------
def pnr_dogrula(pnr):
    pnr = pnr.strip().upper()
    if len(pnr) != 6 or not pnr.isalnum():
        raise GecersizPNRHatasi("PNR 6 karakterli harf/rakam olmalı (örn: PITO42)")
    if pnr not in GECERLI_PNR:
        raise GecersizPNRHatasi(f"{pnr} koduyla bir rezervasyon bulunamadı")
    return pnr


def isim_dogrula(isim):
    isim = isim.strip()
    if len(isim.split()) < 2:
        raise ValueError("Lütfen ad ve soyadınızı birlikte yazın")
    return isim.title()


def bagaj_dogrula(metin):
    kg = float(metin.replace(",", "."))          # Harf girilirse ValueError fırlar
    if kg < 0:
        raise ValueError("Bagaj ağırlığı negatif olamaz")
    if kg > MAX_BAGAJ:
        raise ValueError(f"{MAX_BAGAJ} kg üstü bagaj kargoya verilmelidir")
    if kg > BAGAJ_LIMITI:
        raise BagajAsimiHatasi(kg - BAGAJ_LIMITI)
    return kg


def koltuk_dogrula(koltuk, dolu_koltuklar):
    koltuk = koltuk.strip().upper()
    sira, harf = koltuk[:-1], koltuk[-1:]
    if not sira.isdigit() or int(sira) not in SIRALAR or harf not in HARFLER:
        raise GecersizKoltukHatasi(f"'{koltuk}' geçersiz. Örnek: 12A (sıra 1-20, harf A-F)")
    if koltuk in dolu_koltuklar:
        raise KoltukDoluHatasi(f"{koltuk} dolu 😕 Başka bir koltuk seç")
    return koltuk


def adim(soru, dogrulayici, *ek_parametreler, hak=3):
    """Bir soruyu en fazla `hak` kez sorar. Başarılı olursa sonucu döndürür."""
    for deneme in range(1, hak + 1):
        try:
            return dogrulayici(input(soru), *ek_parametreler)
        except BagajAsimiHatasi as hata:
            ucret = hata.fazla_kg * EK_UCRET_KG
            print(f"   ⚖️ {hata}. Ek ücret: {ucret:.0f} TL")
            if input("   Ödemeyi kabul ediyor musunuz? (e/h) ").strip().lower() == "e":
                return BAGAJ_LIMITI + hata.fazla_kg
        except CheckinHatasi as hata:
            print(f"   ❌ {hata}")
        except ValueError as hata:
            print(f"   ⚠️ {hata if 'could not convert' not in str(hata) else 'Lütfen sayı girin'}")
        print(f"   ({hak - deneme} hakkınız kaldı)")
    raise CheckinHatasi("Çok fazla hatalı deneme")


def main():
    dolu = {f"{random.randint(1, 20)}{random.choice(HARFLER)}" for _ in range(40)}
    dolu.add("12A")  # Herkes cam kenarı 12A'yı ister 😄

    print("✈️  PİTO HAVAYOLLARI · ONLINE CHECK-IN ✈️\n")
    kayit_acik = True
    try:
        pnr = adim("PNR kodunuz: ", pnr_dogrula)
        isim = adim("Ad Soyad: ", isim_dogrula)
        bagaj = adim(f"Bagaj (kg, limit {BAGAJ_LIMITI}): ", bagaj_dogrula)
        print(f"   Boş koltuklardan bazıları: "
              f"{', '.join(sorted({f'{s}{h}' for s in (5, 12, 14) for h in 'ACF'} - dolu)[:6])}")
        koltuk = adim("Koltuk (örn 14C): ", koltuk_dogrula, dolu)
    except CheckinHatasi as hata:
        print(f"\n🚫 Check-in iptal: {hata}. Lütfen danışmaya başvurun.")
    else:
        kapi = random.choice("ABCD") + str(random.randint(1, 30))
        print(f"""
┌──────────────────────────────────────┐
│ 🎫  PİTO HAVAYOLLARI · BİNİŞ KARTI   │
├──────────────────────────────────────┤
│ Yolcu  : {isim:<28}│
│ PNR    : {pnr:<28}│
│ Uçuş   : PT 1923  İST → ADB          │
│ Koltuk : {koltuk:<6} Kapı: {kapi:<15}│
│ Bagaj  : {f'{bagaj:.1f} kg':<28}│
└──────────────────────────────────────┘
İyi uçuşlar! 🛫""")
    finally:
        kayit_acik = False
        print(f"\n📋 Check-in oturumu kapatıldı. (kayıt açık mı? {kayit_acik})")


if __name__ == "__main__":
    main()
