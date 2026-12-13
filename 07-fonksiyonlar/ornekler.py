"""🍳 Dünya 07: Pito'nun Mutfağı (Fonksiyonlar)"""


# --- İlk tarif ---
def menemen_yap():
    print("  🍅 Domatesi doğra → 🫑 Biberi kavur → 🥚 Yumurtayı kır → 🍳 Hazır!")


print("🍳 NERMİN TEYZE'NİN MUTFAĞI\n")
print("Tarif çağrılıyor (2 kere):")
menemen_yap()
menemen_yap()


# --- Parametreler ve varsayılan değerler ---
def menemen_yap_ozel(yumurta=2, sogan_olsun_mu=False):
    sogan = "🧅 soğanlı" if sogan_olsun_mu else "soğansız"
    print(f"  {yumurta} yumurtalı, {sogan} menemen")


print("\nÖzel siparişler:")
menemen_yap_ozel()
menemen_yap_ozel(4)
menemen_yap_ozel(sogan_olsun_mu=True)
menemen_yap_ozel(yumurta=3, sogan_olsun_mu=True)


# --- return ---
def porsiyon_hesapla(kisi_sayisi):
    """Kişi sayısına göre gereken yumurta adedini döndürür."""
    return kisi_sayisi * 2


lazim = porsiyon_hesapla(5)
print(f"\n🥚 5 kişi için {lazim} yumurta, 2 koli alırsam {30 - lazim} artar.")


# --- print vs return ---
def sadece_gosterir(x):
    print(f"  (ekrana yazdım: {x * 2})")


def teslim_eder(x):
    return x * 2


sonuc1 = sadece_gosterir(5)
sonuc2 = teslim_eder(5)
print(f"  print'li tariften gelen: {sonuc1}  | return'lü tariften gelen: {sonuc2}")


# --- return tarifi bitirir ---
def tadina_bak(tuz_kasigi):
    if tuz_kasigi > 3:
        return "🤢 Çok tuzlu!"
    if tuz_kasigi == 0:
        return "😐 Tuzsuz..."
    return "😋 Harika!"


for tuz in [0, 2, 5]:
    print(f"🧂 {tuz} kaşık tuz → {tadina_bak(tuz)}")


# --- Birden fazla tabak ---
def alisveris_listesi(kisi):
    return kisi * 2, kisi * 1, kisi * 0.5


yumurta, domates, biber = alisveris_listesi(4)
print(f"\n🛒 4 kişi: {yumurta} yumurta, {domates} domates, {biber:.0f} biber")


# --- Scope ---
def sos_yap():
    gizli_baharat = "kimyon"
    return f"sos hazır ({gizli_baharat}lı)"


print("\n🫙", sos_yap())
try:                               # Dünya 08'de göreceğiz
    print(gizli_baharat)
except NameError:
    print("🔒 gizli_baharat dışarıdan görünmüyor (scope)")


# --- *args ve **kwargs ---
def salata_yap(*sebzeler):
    return f"🥗 Salata: {', '.join(sebzeler)} ({len(sebzeler)} malzeme)"


def kahve_siparisi(isim, **ozellikler):
    detay = ", ".join(f"{k}={v}" for k, v in ozellikler.items())
    return f"☕ {isim} için kahve: {detay}"


print()
print(salata_yap("marul", "domates"))
print(salata_yap("roka", "nar", "ceviz", "peynir"))
print(kahve_siparisi("Pito", boy="büyük", seker=2, sut="yulaf"))

# --- Değiştirilebilir varsayılan değer tuzağı ---
def kotu_sepet(urun, sepet=[]):        # ❌ Liste tüm çağrılarda PAYLAŞILIR
    sepet.append(urun)
    return sepet


def iyi_sepet(urun, sepet=None):       # ✅ Her çağrıda yeni liste
    if sepet is None:
        sepet = []
    sepet.append(urun)
    return sepet


print("\n🪤 Kötü sepet:", kotu_sepet("un"), kotu_sepet("şeker"), "😱")
print("✅ İyi sepet :", iyi_sepet("un"), iyi_sepet("şeker"))

# --- lambda ile sıralama ---
yemekler = [("Menemen", 15), ("Mantı", 60), ("Pilav", 25), ("Çorba", 30)]
print("\n⏱️ Pişme süresine göre:")
for ad, dk in sorted(yemekler, key=lambda yemek: yemek[1]):
    print(f"  {ad:<8} {dk} dk")

print("🍽️ Sadece 30 dk altı:", [ad for ad, dk in yemekler if dk < 30])


# --- Özyineleme ---
def faktoriyel(n):
    if n <= 1:
        return 1
    return n * faktoriyel(n - 1)


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print(f"\n🪆 5! = {faktoriyel(5)}  |  Fibonacci(20) = {fibonacci(20)}")


# --- Palindrom ---
def palindrom_mu(metin):
    temiz = metin.replace(" ", "").lower()
    return temiz == temiz[::-1]


print("🔄 'Ey Edip Adanada pide ye' palindrom mu?", palindrom_mu("Ey Edip Adanada pide ye"))
