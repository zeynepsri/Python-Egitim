"""
🛠️ Dünya 06 Projesi: Takas Asistanı 🃏

Albümde 1-30 arası numaralı 30 robot çıkartması var.
- ROBOTLAR sözlüğü: numara → robot adı (albümün kendisi)
- Pito'nun elindeki çıkartmalar bir liste (çiftler dahil!)

Asistan şunları yapar:
  1) Albüm durumu: kaç tane var, yüzde kaç dolu, nadirler
  2) Eksik listesi
  3) Çift listesi (sayma kalıbı ile)
  4) Arkadaşın elindekilerle ADİL takas önerisi (küme işlemleri)
  5) Yeni paket aç (rastgele 5 çıkartma)

Bu dünyada öğrendiklerin: sözlük, sayma kalıbı, .get(), küme işlemleri
"""
import random

ROBOTLAR = {
    1: "Demir Dev", 2: "Paslı Pete", 3: "Volt Kız", 4: "Çaydanlık Bot",
    5: "Simitçi Robo", 6: "Martı-X", 7: "Vapur Kaptanı", 8: "Lodos",
    9: "Bakkal Amca 3000", 10: "Kedi Tırmalayan", 11: "Mangal Ustası", 12: "Pito ✨",
    13: "Dolmuş-Tron", 14: "Galata Nöbetçisi", 15: "Lahmacun Lazer", 16: "Çınar Bekçisi",
    17: "Ayran Kalkanı", 18: "Kumpir Kral", 19: "Boğaz Gözcüsü", 20: "Şehir Hatları",
    21: "Lale Robotu", 22: "Fırıncı Fırtına", 23: "Tavla Ustası", 24: "Okey Bot",
    25: "Nazar Kalkanı", 26: "Çay Ocağı-9", 27: "Kızkulesi Muhafızı", 28: "Pide Pilot",
    29: "Midye Mekanik", 30: "Efsane Ece 🌟",
}
NADIRLER = {12, 30}   # Parlak çıkartmalar (küme!)

pito_elindeki = [1, 2, 2, 3, 5, 5, 5, 7, 8, 12, 14, 14, 18, 21, 22, 22, 25, 27]


def sayim_yap(liste):
    """Hangi çıkartmadan kaç tane olduğunu sayar (sayma kalıbı)."""
    sayac = {}
    for numara in liste:
        sayac[numara] = sayac.get(numara, 0) + 1
    return sayac


while True:
    sayac = sayim_yap(pito_elindeki)
    sahip = set(sayac)                         # Sözlüğün anahtarlarından küme
    tum_numaralar = set(ROBOTLAR)
    eksikler = tum_numaralar - sahip
    # Fazlalar: {numara: kaç tane fazla}. Bu tek satırlık yazıma "comprehension"
    # denir, Dünya 13'te öğreneceğiz. Döngüyle yazılmış hali:
    #   ciftler = {}
    #   for n, adet in sayac.items():
    #       if adet > 1:
    #           ciftler[n] = adet - 1
    ciftler = {n: adet - 1 for n, adet in sayac.items() if adet > 1}

    print("\n" + "═" * 44)
    print(f"🃏 Albüm: {len(sahip)}/{len(ROBOTLAR)} (%{len(sahip) * 100 // len(ROBOTLAR)})"
          f"   Çift: {sum(ciftler.values())} adet")
    print("═" * 44)
    print("1) Eksiklerim   2) Çiftlerim   3) Takas önerisi")
    print("4) 🎁 Paket aç   5) Albümü göster   0) Çıkış")
    secim = input("> ").strip()

    if secim == "1":
        print(f"\n📭 {len(eksikler)} eksik:")
        for n in sorted(eksikler):
            yildiz = " 🌟 NADİR" if n in NADIRLER else ""
            print(f"  #{n:>2} {ROBOTLAR[n]}{yildiz}")

    elif secim == "2":
        if not ciftler:
            print("Hiç çiftin yok!")
        for n, fazla in sorted(ciftler.items()):
            print(f"  #{n:>2} {ROBOTLAR[n]:<18} x{fazla} fazla")

    elif secim == "3":
        girdi = input("Arkadaşının elindeki numaralar (virgülle): ")
        arkadas_listesi = [int(x) for x in girdi.split(",") if x.strip().isdigit()]
        arkadas_sayac = sayim_yap(arkadas_listesi)
        arkadas_ciftleri = {n for n, adet in arkadas_sayac.items() if adet > 1}
        arkadas_sahip = set(arkadas_sayac)

        # Ben ondan ne alabilirim? → Onun ÇİFTİ olan ve bende EKSİK olanlar
        alabilirim = arkadas_ciftleri & eksikler
        # Ben ona ne verebilirim? → Benim ÇİFTİM olan ve onda OLMAYANLAR
        verebilirim = set(ciftler) - arkadas_sahip

        adil_sayi = min(len(alabilirim), len(verebilirim))
        if adil_sayi == 0:
            print("😕 Şu an adil bir takas yok. Başka bir arkadaşa sor!")
        else:
            al = sorted(alabilirim)[:adil_sayi]
            ver = sorted(verebilirim)[:adil_sayi]
            print(f"\n🤝 {adil_sayi}'e {adil_sayi} ADİL TAKAS ÖNERİSİ")
            print("  Sen verirsin :", ", ".join(f"#{n} {ROBOTLAR[n]}" for n in ver))
            print("  Sen alırsın  :", ", ".join(f"#{n} {ROBOTLAR[n]}" for n in al))
            if input("Takası yapalım mı? (e/h) ").strip().lower() == "e":
                for n in ver:
                    pito_elindeki.remove(n)
                pito_elindeki.extend(al)
                print("✅ Takas tamam!")

    elif secim == "4":
        paket = [random.randint(1, 30) for _ in range(5)]
        print("\n🎁 Paketten çıkanlar:")
        for n in paket:
            etiket = "🆕 YENİ!" if n not in sahip else "çift"
            if n in NADIRLER and n not in sahip:
                etiket = "🌟🌟 NADİR VE YENİ!! 🌟🌟"
            print(f"  #{n:>2} {ROBOTLAR[n]:<18} {etiket}")
            sahip.add(n)
        pito_elindeki.extend(paket)

    elif secim == "5":
        for n, ad in ROBOTLAR.items():
            kutu = f"[{ad}]" if n in sahip else "[   ????   ]"
            print(f"#{n:>2} {kutu:<22}", end="\n" if n % 3 == 0 else "")

    elif secim == "0":
        print("🃏 Bol çıkartmalı günler! 👋")
        break
