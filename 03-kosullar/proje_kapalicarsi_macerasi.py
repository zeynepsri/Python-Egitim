"""
🛠️ Dünya 03 Projesi: Kapalıçarşı'dan Kaçış 🧞

Kendi maceranı seç tarzı bir yazı oyunu.
Pito Kapalıçarşı'da kayboldu. Çarşı kapanmadan çıkışı bulmalı!

Sadece bu dünyada öğrendiklerimizi kullanıyoruz:
if / elif / else, iç içe koşullar, and / or, match, input()

Haritayı (spoiler!) görmek için dosyanın en altına bak.
"""

print("""
🏮 ═══════════════════════════════════════ 🏮
      KAPALIÇARŞI'DAN KAÇIŞ
🏮 ═══════════════════════════════════════ 🏮

Saat 18:45. Çarşı 19:00'da kapanıyor.
Pito bir saattir aynı fincan takımına bakıyor ve...
kaybolduğunu fark ediyor. 😰
""")

isim = input("Pito'ya yardım edecek kahramanın adı ne? ").strip() or "Gizemli Yolcu"
print(f"\n🤖 Pito: {isim}! Sen geldin, artık kurtulduk. Hangi yöne gidelim?\n")

print("Önünde üç yol var:")
print("  1) 🏺 Bakırcılar Sokağı (çok gürültülü)")
print("  2) 💍 Kuyumcular Caddesi (çok parlak)")
print("  3) 🫖 Küçük bir çay ocağı")
secim = input("> ").strip()

match secim:
    # ---------------- YOL 1: BAKIRCILAR ----------------
    case "1":
        print("\n🔨 Tak tak tak! Bakırcılar her yerde.")
        print("Bir usta sana bakıp gülümsüyor: 'Kayboldun değil mi?'")
        cevap = input("Ona yol sorar mısın? (e/h) > ").strip().lower()

        if cevap == "e":
            print("\n👴 Usta: 'Sağdan git, ikinci çeşmeden sola dön.'")
            yon = input("Hangi çeşmeden döneceksin? (1/2) > ").strip()
            if yon == "2":
                print("\n🚪 NURUOSMANİYE KAPISI! Dışarıdasın! 🎉")
                sonuc = "kazandi"
            else:
                print("\n🌀 Yanlış çeşme... Kendini yine fincan takımının önünde buldun.")
                sonuc = "kaybetti"
        else:
            print("\n😤 Pito: 'Erkekler yol sormaz' diye bir şey duymuştum, sen de mi?")
            print("Saat 19:00. Kepenkler iniyor... 🔒")
            sonuc = "kaybetti"

    # ---------------- YOL 2: KUYUMCULAR ----------------
    case "2":
        print("\n✨ Gözlerin kamaştı. Her vitrin altın dolu.")
        print("Bir kuyumcu: 'Gel abla, gel abi! Bakmak bedava!'")
        para = int(input("Cebinde kaç TL var? > ") or 0)

        if para >= 10000:
            print("\n💍 Bir yüzük aldın. Kuyumcu o kadar mutlu oldu ki seni kapıya kadar geçirdi.")
            print("🚪 BEYAZIT KAPISI! Dışarıdasın (ama cüzdanın biraz hafif). 🎉")
            sonuc = "kazandi"
        elif para > 0:
            print("\n🤝 Kuyumcu nazikçe gülümsedi ve bir harita çizdi.")
            harita = input("Haritaya bakınca sağ mı sol mu? (sag/sol) > ").strip().lower()
            if harita == "sag" or harita == "sağ":
                print("\n🚪 MAHMUTPAŞA KAPISI! Dışarıdasın! 🎉")
                sonuc = "kazandi"
            else:
                print("\n🧶 Haritayı ters tuttun. Bir halı dükkânındasın. Çay ikram edildi.")
                sonuc = "hali"
        else:
            print("\n😶 Kuyumcu bir anda çok meşgul oldu. Saat 19:00. Kepenkler iniyor...")
            sonuc = "kaybetti"

    # ---------------- YOL 3: ÇAY OCAĞI ----------------
    case "3":
        print("\n🫖 Çaycı: 'Otur hele, bir çay iç, sonra düşünürsün.'")
        bardak = int(input("Kaç bardak çay içersin? > ") or 0)

        if bardak == 0:
            print("\n😐 Çaycı alındı. Seni hiç yardım etmeden uğurladı.")
            sonuc = "kaybetti"
        elif 1 <= bardak <= 3:
            print("\n😊 Çaycı: 'Gördün mü bak, kafan açıldı!'")
            print("Arka kapıdan gizli bir geçit gösterdi.")
            print("🚪 GİZLİ GEÇİT! Dışarıdasın! Bu yolu çok az kişi bilir. 🏆")
            sonuc = "gizli"
        else:
            print(f"\n🫨 {bardak} bardak çay?! Kalbin küt küt atıyor.")
            print("O kadar hızlı koştun ki... bir halı dükkânına daldın.")
            sonuc = "hali"

    case _:
        print("\n🤔 Pito: 'Öyle bir yol yok ki?!' Kararsızlıktan saat 19:00 oldu.")
        sonuc = "kaybetti"

# ---------------- FİNAL ----------------
print("\n" + "═" * 45)
if sonuc == "kazandi":
    print(f"🎉 TEBRİKLER {isim}! Pito'yu kurtardın!")
elif sonuc == "gizli":
    print(f"🏆 EFSANE FİNAL! {isim}, gizli geçidi buldun!")
elif sonuc == "hali":
    print("🧞 HALI FİNALİ: Pito 3 halı aldı. Evde yeri yok ama çok mutlu.")
else:
    print("🔒 Pito geceyi çarşıda geçirdi. Sabah 9'da ilk çıkan o oldu.")
    print("   Tekrar oyna, başka bir yol dene!")
print("═" * 45)

# ┌──────────── 🗺️ HARİTA (SPOILER) ────────────┐
# │ 1 Bakırcılar → yol sor (e) → 2. çeşme   ✅    │
# │ 2 Kuyumcular → 10000+ TL                ✅    │
# │              → biraz para → sağ          ✅    │
# │ 3 Çay ocağı  → 1-3 bardak               🏆    │
# └───────────────────────────────────────────────┘
