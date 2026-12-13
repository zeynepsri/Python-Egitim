"""
🛠️ Dünya 10 Projesi: Pito Çilingir 🔐
Pito kapı değil, ŞİFRE anahtarı yapıyor.

- Uzunluk ve karakter türlerini kullanıcı seçer
- Kriptografik olarak güvenli 'secrets' modülü kullanılır
  (random modülü tahmin edilebilir, şifre için KULLANILMAMALIDIR)
- Her seçilen türden en az bir karakter garanti edilir
- Şifre gücü puanlanır
- Akılda kalıcı "kelime tabanlı şifre" (passphrase) seçeneği

Bu dünyada öğrendiklerin: import, standart kütüphane (secrets, string), any()
"""
import secrets
import string

KELIMELER = [
    "marti", "simit", "vapur", "lodos", "kumpir", "galata", "cinar", "fener",
    "ayran", "tavla", "lale", "kedi", "bogaz", "nazar", "midye", "dolmus",
]  # Türkçe karakter yok: her klavyede yazılabilsin


def sifre_uret(uzunluk=16, buyuk=True, kucuk=True, rakam=True, sembol=True):
    havuzlar = []
    if buyuk:
        havuzlar.append(string.ascii_uppercase)
    if kucuk:
        havuzlar.append(string.ascii_lowercase)
    if rakam:
        havuzlar.append(string.digits)
    if sembol:
        havuzlar.append("!@#$%^&*-_=+?")

    if not havuzlar:
        raise ValueError("En az bir karakter türü seçilmelidir")
    if uzunluk < len(havuzlar):
        raise ValueError(f"Uzunluk en az {len(havuzlar)} olmalıdır")

    # Her türden en az bir karakter
    karakterler = [secrets.choice(h) for h in havuzlar]
    tum_havuz = "".join(havuzlar)
    karakterler += [secrets.choice(tum_havuz) for _ in range(uzunluk - len(karakterler))]

    # Güvenli karıştırma
    secrets.SystemRandom().shuffle(karakterler)
    return "".join(karakterler)


def kelime_sifresi(kelime_sayisi=4, ayirici="-"):
    kelimeler = [secrets.choice(KELIMELER) for _ in range(kelime_sayisi)]
    return ayirici.join(kelimeler) + ayirici + str(secrets.randbelow(100))


def guc_puani(sifre):
    puan = 0
    if len(sifre) >= 8:
        puan += 1
    if len(sifre) >= 12:
        puan += 1
    if len(sifre) >= 16:
        puan += 1
    if any(c.isupper() for c in sifre):
        puan += 1
    if any(c.islower() for c in sifre):
        puan += 1
    if any(c.isdigit() for c in sifre):
        puan += 1
    if any(not c.isalnum() for c in sifre):
        puan += 1

    if puan <= 3:
        return puan, "Zayıf 🔴"
    if puan <= 5:
        return puan, "Orta 🟡"
    return puan, "Güçlü 🟢"


def evet_mi(soru):
    return input(f"{soru} (E/h): ").strip().lower() != "h"


def main():
    print("🔐 PİTO ÇİLİNGİR · Her kapıya bir anahtar\n1) 🗝️  Kırılmaz şifre\n2) 🧠 Akılda kalan kelime şifresi\n3) 🔍 Şifremi test et")
    secim = input("Seçim: ").strip()

    if secim == "3":
        sifre = input("Test edilecek şifre: ")
    elif secim == "2":
        sayi = int(input("Kaç kelime? [4]: ") or 4)
        sifre = kelime_sifresi(sayi)
    else:
        uzunluk = int(input("Uzunluk [16]: ") or 16)
        try:
            sifre = sifre_uret(
                uzunluk,
                buyuk=evet_mi("Büyük harf"),
                kucuk=evet_mi("Küçük harf"),
                rakam=evet_mi("Rakam"),
                sembol=evet_mi("Sembol"),
            )
        except ValueError as hata:
            print("❌", hata)
            return

    puan, seviye = guc_puani(sifre)
    print(f"\n🗝️  Şifre: {sifre}")
    print(f"💪 Sağlamlık: {seviye} ({puan}/7)")
    if puan <= 3:
        print("👨‍🔧 Pito: 'Bu kilidi bir ataçla açarım. Değiştir bunu!'")


if __name__ == "__main__":
    main()
