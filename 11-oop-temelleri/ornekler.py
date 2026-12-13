"""⚔️ Dünya 11: Karakter Yaratma Ekranı (Sınıflar ve Nesneler)"""

print("⚔️ KARAKTER YARATMA EKRANI\n")

# --- Önce sözlüklerle (eski yol) ---
sovalye_sozluk = {"ad": "Ayşe", "can": 100, "guc": 15}
sovalye_sozluk["güç"] = 99          # Yazım hatası → yeni anahtar oluştu, kimse fark etmedi 😱
print("Sözlük yolu:", sovalye_sozluk)


# --- Şimdi sınıfla ---
class Kahraman:
    MAX_CAN = 100                 # Sınıf niteliği: herkes için aynı
    yaratilan = 0

    def __init__(self, ad, sinif, guc):
        self.ad = ad              # Nesne nitelikleri: her kahramana özel
        self.sinif = sinif
        self.guc = guc
        self._can = Kahraman.MAX_CAN      # "_" → doğrudan değiştirme
        self.envanter = []
        Kahraman.yaratilan += 1

    # --- Yetenekler (metotlar) ---
    def saldir(self, hedef):
        hedef.hasar_al(self.guc)
        print(f"  ⚔️ {self.ad} → {hedef.ad}: {self.guc} hasar! ({hedef.ad} can: {hedef.can()})")

    def hasar_al(self, miktar):
        self._can = max(0, self._can - miktar)     # Can eksiye düşmez

    def iyiles(self, miktar=20):
        self._can = min(Kahraman.MAX_CAN, self._can + miktar)   # 100'ü geçmez
        print(f"  💚 {self.ad} iyileşti → {self._can}")

    def can(self):
        return self._can

    def hayatta_mi(self):
        return self._can > 0

    def esya_al(self, esya):
        self.envanter.append(esya)
        self.guc += esya.bonus
        print(f"  🎒 {self.ad} '{esya.ad}' aldı! Güç +{esya.bonus} → {self.guc}")

    def __str__(self):
        cubuk = "█" * (self._can // 10) + "░" * (10 - self._can // 10)
        return f"{self.sinif} {self.ad:<6} ❤️ [{cubuk}] {self._can:>3}  ⚔️ {self.guc}"


class Esya:
    def __init__(self, ad, bonus):
        self.ad = ad
        self.bonus = bonus


# --- Kahramanları yarat ---
ayse = Kahraman("Ayşe", "🛡️", 15)
pito = Kahraman("Pito", "🧙", 25)
print("\nYaratılan kahramanlar:")
print(" ", ayse)
print(" ", pito)
print(f"  Toplam yaratılan: {Kahraman.yaratilan} | Herkesin max canı: {Kahraman.MAX_CAN}")

# --- Yetenekleri kullan ---
print("\n🏟️ Antrenman düellosu:")
ayse.saldir(pito)
pito.saldir(ayse)
ayse.saldir(pito)
pito.iyiles(50)              # 100'ü geçmeyecek
ayse.esya_al(Esya("Ateş Kılıcı 🔥", 10))
ayse.saldir(pito)

print("\nDurum:")
print(" ", ayse)
print(" ", pito)

# --- Kapsülleme koruması ---
ayse.hasar_al(500)
print(f"\n🛡️ 500 hasar sonrası Ayşe'nin canı: {ayse.can()} (eksiye düşmedi)")
print(f"   Ayşe hayatta mı? {ayse.hayatta_mi()}")

# --- Nesneler birbirinden bağımsız ---
print(f"\n🧪 Pito'nun envanteri: {pito.envanter} | Ayşe'nin: {[e.ad for e in ayse.envanter]}")

# --- self aslında ne? ---
print("\n🔍 ayse.saldir(pito) aslında şu demek: Kahraman.saldir(ayse, pito)")
Kahraman.saldir(pito, ayse)   # Aynı şey, uzun yoldan


# --- Bir de basit bir sınıf: Dikdörtgen ---
class Dikdortgen:
    def __init__(self, en, boy):
        self.en, self.boy = en, boy

    def alan(self):
        return self.en * self.boy

    def kare_mi(self):
        return self.en == self.boy

    def __str__(self):
        return f"▭ {self.en}x{self.boy} (alan {self.alan()}{', KARE' if self.kare_mi() else ''})"


print()
for d in [Dikdortgen(3, 5), Dikdortgen(4, 4)]:
    print(d)
