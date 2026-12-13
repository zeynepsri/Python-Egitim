"""
🛠️ Dünya 11 Projesi: Pito'nun Arenası ⚔️

Sıra tabanlı mini RPG.
  - Kahramanını yarat: Şövalye 🛡️ (çok can), Büyücü 🧙 (çok güç), Okçu 🏹 (çok kritik)
  - Canavarlar sırayla gelir, her biri bir öncekinden güçlü
  - Her tur: Saldır / İksir iç / Kaç
  - Kritik vuruş şansı, tecrübe, seviye atlama

Sınıflar:
  Iksir    → basit bir eşya
  Kahraman → oyuncu
  Canavar  → düşman

Bu dünyada öğrendiklerin: class, __init__, self, metotlar, sınıf niteliği,
__str__, kapsülleme (_can), nesneler arası etkileşim
"""
import random

SINIF_AYARLARI = {
    "1": ("🛡️ Şövalye", 130, 14, 0.10),   # (ad, can, güç, kritik şansı)
    "2": ("🧙 Büyücü", 80, 24, 0.15),
    "3": ("🏹 Okçu", 100, 17, 0.35),
}


class Iksir:
    def __init__(self, ad="Kırmızı İksir 🧪", iyilestirme=40):
        self.ad = ad
        self.iyilestirme = iyilestirme


class Kahraman:
    TECRUBE_ESIGI = 100

    def __init__(self, ad, sinif, can, guc, kritik_sansi):
        self.ad = ad
        self.sinif = sinif
        self.max_can = can
        self._can = can
        self.guc = guc
        self.kritik_sansi = kritik_sansi
        self.seviye = 1
        self.tecrube = 0
        self.altin = 0
        self.iksirler = [Iksir(), Iksir()]

    @property
    def can(self):                  # Dışarıdan okunabilir ama doğrudan yazılamaz
        return self._can            # (@property'yi Dünya 12'de detaylı göreceğiz)

    def hayatta_mi(self):
        return self._can > 0

    def hasar_al(self, miktar):
        self._can = max(0, self._can - miktar)

    def saldir(self, hedef):
        hasar = self.guc + random.randint(-3, 3)
        if random.random() < self.kritik_sansi:
            hasar *= 2
            print("   💥 KRİTİK VURUŞ!")
        hedef.hasar_al(hasar)
        print(f"   ⚔️  {self.ad} → {hedef.ad}: {hasar} hasar")

    def iksir_ic(self):
        if not self.iksirler:
            print("   🫙 İksirin kalmadı!")
            return False
        iksir = self.iksirler.pop()
        eski = self._can
        self._can = min(self.max_can, self._can + iksir.iyilestirme)
        print(f"   🧪 {iksir.ad} içtin: +{self._can - eski} can")
        return True

    def tecrube_kazan(self, miktar):
        self.tecrube += miktar
        print(f"   ✨ +{miktar} tecrübe")
        while self.tecrube >= Kahraman.TECRUBE_ESIGI:
            self.tecrube -= Kahraman.TECRUBE_ESIGI
            self.seviye_atla()

    def seviye_atla(self):
        self.seviye += 1
        self.max_can += 15
        self._can = self.max_can          # Seviye atlayınca can dolar
        self.guc += 4
        print(f"   🎉 SEVİYE ATLADIN! Seviye {self.seviye} | Max can {self.max_can} | Güç {self.guc}")

    def __str__(self):
        dolu = round(self._can / self.max_can * 12)
        cubuk = "█" * dolu + "░" * (12 - dolu)
        return (f"{self.sinif} {self.ad} Sv.{self.seviye}  ❤️ [{cubuk}] {self._can}/{self.max_can}"
                f"  ⚔️ {self.guc}  🧪x{len(self.iksirler)}  💰{self.altin}")


class Canavar:
    TURLER = [
        ("🐀 Kanalizasyon Faresi", 40, 6),
        ("🐺 Gece Kurdu", 60, 10),
        ("🧟 Paslı Zombi", 85, 13),
        ("🐉 Galata Ejderi", 140, 18),
    ]

    def __init__(self, dalga):
        ad, can, guc = Canavar.TURLER[min(dalga, len(Canavar.TURLER) - 1)]
        carpan = 1 + max(0, dalga - len(Canavar.TURLER) + 1) * 0.3   # Son canavardan sonra güçlenir
        self.ad = ad
        self.max_can = int(can * carpan)
        self._can = self.max_can
        self.guc = int(guc * carpan)
        self.odul_tecrube = 30 + dalga * 25
        self.odul_altin = random.randint(5, 15) * (dalga + 1)

    def hayatta_mi(self):
        return self._can > 0

    def hasar_al(self, miktar):
        self._can = max(0, self._can - miktar)

    def saldir(self, hedef):
        hasar = self.guc + random.randint(-2, 2)
        hedef.hasar_al(hasar)
        print(f"   🩸 {self.ad} → {hedef.ad}: {hasar} hasar")

    def __str__(self):
        return f"{self.ad}  ❤️ {self._can}/{self.max_can}  ⚔️ {self.guc}"


def kahraman_yarat():
    print("🎮 KARAKTER YARATMA EKRANI")
    ad = input("Kahramanının adı: ").strip() or "İsimsiz"
    for tus, (sinif, can, guc, kritik) in SINIF_AYARLARI.items():
        print(f"  {tus}) {sinif:<10} ❤️ {can:<4} ⚔️ {guc:<3} 💥 %{int(kritik * 100)}")
    secim = input("Sınıf seç: ").strip()
    sinif, can, guc, kritik = SINIF_AYARLARI.get(secim, SINIF_AYARLARI["1"])
    return Kahraman(ad, sinif, can, guc, kritik)


def savas(kahraman, canavar):
    """Kahraman kazanırsa True, kaybederse False, kaçarsa None döndürür."""
    print(f"\n⚠️  Arenaya {canavar.ad} girdi!")
    while kahraman.hayatta_mi() and canavar.hayatta_mi():
        print(f"\n   {kahraman}\n   {canavar}")
        hamle = input("   [S]aldır  [İ]ksir  [K]aç > ").strip().lower()
        if hamle in ("i", "ı"):
            if not kahraman.iksir_ic():
                continue
        elif hamle == "k":
            if random.random() < 0.5:
                print("   🏃 Kaçmayı başardın!")
                return None
            print("   🚫 Kaçamadın!")
        else:
            kahraman.saldir(canavar)
        if canavar.hayatta_mi():
            canavar.saldir(kahraman)
    return kahraman.hayatta_mi()


def main():
    kahraman = kahraman_yarat()
    print(f"\n✨ {kahraman.ad} doğdu!\n   {kahraman}")

    dalga = 0
    while True:
        canavar = Canavar(dalga)
        sonuc = savas(kahraman, canavar)
        if sonuc is False:
            print(f"\n💀 {kahraman.ad} yenildi... {dalga} canavar devirdin. Efsanen anlatılacak.")
            break
        if sonuc:
            print(f"\n🏆 Kazandın! +{canavar.odul_altin} altın")
            kahraman.altin += canavar.odul_altin
            kahraman.tecrube_kazan(canavar.odul_tecrube)
            if random.random() < 0.4:
                kahraman.iksirler.append(Iksir())
                print("   🎁 Canavar bir iksir düşürdü!")
            dalga += 1
        if input("\nArenaya devam? (e/h) ").strip().lower() != "e":
            print(f"\n🏠 {kahraman.ad} {kahraman.altin} altınla eve döndü. Akıllıca! 👋")
            break


if __name__ == "__main__":
    main()
