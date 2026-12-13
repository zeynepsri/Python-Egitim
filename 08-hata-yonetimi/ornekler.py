"""✈️ Dünya 08: Kokpit (Hata Yönetimi)"""

print("✈️ PİTO'NUN UÇUŞ SİMÜLATÖRÜ\n")

# --- Arıza kataloğu: her hatayı bir kere görelim ---
print("📕 ARIZA KATALOĞU")
arizalar = {
    "Göstergeye harf": lambda: int("yirmi"),
    "Benzin + mazot": lambda: "5" + 5,
    "0 saatte uçuş": lambda: 100 / 0,
    "Olmayan koltuk": lambda: ["1A", "1B"][9],
    "Yanlış kapı kodu": lambda: {"A": 1}["B"],
    "Uçuş planı yok": lambda: open("olmayan_plan.txt"),
}
for aciklama, ariza in arizalar.items():
    try:
        ariza()
    except Exception as hata:   # Sadece GÖSTERMEK için hepsini yakalıyoruz
        print(f"  {aciklama:<17} → {type(hata).__name__}: {hata}")


# --- try / except / else / finally ---
def menzil_hesapla(yakit):
    print(f"\n🛫 Yakıt: {yakit!r}")
    try:
        menzil = 10000 / int(yakit)
    except ValueError:
        print("  ⚠️ Yakıt sayıyla girilmeli!")
        return None
    except ZeroDivisionError:
        print("  ⚠️ Yakıt sıfır, kalkış iptal!")
        return None
    else:
        print(f"  ✅ Menzil: {menzil:.0f} km")
        return menzil
    finally:
        print("  🛬 Kontrol listesi tamamlandı (finally her zaman çalışır)")


menzil_hesapla("50")
menzil_hesapla("sıfır")
menzil_hesapla("0")


# --- raise: alarmı sen çal ---
DEPO_KAPASITESI = 5000


def yakit_ayarla(litre):
    if not isinstance(litre, (int, float)):
        raise TypeError("Yakıt sayı olmalı")
    if litre < 0:
        raise ValueError("Yakıt negatif olamaz!")
    if litre > DEPO_KAPASITESI:
        raise ValueError(f"Depo {DEPO_KAPASITESI} L, {litre} L sığmaz!")
    return litre


print("\n⛽ Yakıt ayarlama:")
for deger in [3000, -50, 9000, "dolu"]:
    try:
        print(f"  ✅ {yakit_ayarla(deger)} L yüklendi")
    except (ValueError, TypeError) as hata:
        print(f"  🚨 {deger!r}: {hata}")


# --- Kendi arıza kodlarımız ---
class UcusHatasi(Exception):
    """Tüm uçuş hatalarının atası."""


class YakitYetersizHatasi(UcusHatasi):
    pass


class HavaKotuHatasi(UcusHatasi):
    pass


def kalkis_kontrol(yakit, gereken, ruzgar_hizi):
    if yakit < gereken:
        raise YakitYetersizHatasi(f"{gereken - yakit} L yakıt eksik")
    if ruzgar_hizi > 60:
        raise HavaKotuHatasi(f"Rüzgar {ruzgar_hizi} km/s, limit 60")
    return "🛫 Kalkışa izin verildi!"


print("\n🗼 Kule kontrolü:")
for ucus in [(3000, 2500, 20), (1000, 2500, 20), (3000, 2500, 85)]:
    try:
        print("  ", kalkis_kontrol(*ucus))
    except UcusHatasi as hata:      # Atayı yakalarsan tüm çocuklarını da yakalarsın
        print(f"   ❌ {type(hata).__name__}: {hata}")


# --- Kullanıcı doğru girene kadar sor (simülasyon) ---
def guvenli_sayi_al(girdiler):
    """Gerçekte input() kullanılır; burada örnek girdileri sırayla deniyoruz."""
    for girdi in girdiler:
        try:
            sayi = int(girdi)
        except ValueError:
            print(f"   '{girdi}' sayı değil, tekrar...")
            continue
        return sayi


print("\n🔢 Yolcu sayısı soruluyor:")
print("   Alınan:", guvenli_sayi_al(["yüz", "1O0", "180"]))

# --- LBYL vs EAFP ---
kapi_kodlari = {"A1": "1234", "B2": "9876"}
print("\n🚪 Kapı C3:")
if "C3" in kapi_kodlari:                        # LBYL
    print(kapi_kodlari["C3"])
else:
    print("   LBYL: Kod yok")
try:                                            # EAFP
    print(kapi_kodlari["C3"])
except KeyError:
    print("   EAFP: Kod yok")
