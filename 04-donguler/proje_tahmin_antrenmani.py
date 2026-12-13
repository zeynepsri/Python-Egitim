"""
🛠️ Dünya 04 Projesi: Kaan Hoca'nın Tahmin Antrenmanı

Kaan Hoca bugün 1-100 arası kaç şınav çekeceğini aklına tuttu.
7 tahmin hakkın var. Her tahminde ipucu veriyor.
Kaçıncı denemede bildiğine göre bir unvan kazanıyorsun.
Oyun bitince "bir set daha?" diye soruyor.

Bu dünyada öğrendiklerin: while True + break, for + else, continue,
sayaç, en iyi skoru tutma
"""
import random   # Rastgele sayı için (Dünya 10'da detaylı)

MAX_HAK = 7
en_iyi_skor = None
oyun_sayisi = 0

print("🏋️ KAAN HOCA'NIN TAHMİN ANTRENMANI 🏋️")
print("Hoca bugün kaç şınav çekecek? Bil bakalım!\n")

while True:                                   # Dış döngü: oyun tekrarı
    sinav_sayisi = random.randint(1, 100)
    oyun_sayisi += 1
    print(f"💪 Kaan Hoca: 'Aklımda 1 ile 100 arası bir sayı var. {MAX_HAK} hakkın var!'")

    for deneme in range(1, MAX_HAK + 1):      # İç döngü: tahminler
        girdi = input(f"  [{deneme}/{MAX_HAK}] Tahminin: ").strip()

        if not girdi.isdigit():
            print("  🤨 'Sayı söyle evlat, sayı!'")
            continue                          # Bu tur boşa gitti, sonraki tura geç

        tahmin = int(girdi)

        if tahmin == sinav_sayisi:
            print(f"  🎉 'Bildin! Tam {sinav_sayisi} şınav!'")
            if deneme <= 3:
                unvan = "🥇 Akıl Hocası"
            elif deneme <= 5:
                unvan = "🥈 Salon Müdavimi"
            else:
                unvan = "🥉 Çaylak Sporcu"
            print(f"  {deneme}. denemede bildin. Unvanın: {unvan}")

            if en_iyi_skor is None or deneme < en_iyi_skor:
                en_iyi_skor = deneme
                print("  🏆 YENİ REKOR!")
            break

        fark = abs(tahmin - sinav_sayisi)    # abs = mutlak değer (eksiyi atar)
        if tahmin < sinav_sayisi:
            ipucu = "⬆️  'Daha ÇOK çekerim, beni hafife alma!'"
        else:
            ipucu = "⬇️  'O kadar da değil, insafa gel!'"

        if fark <= 3:
            ipucu += "  🔥 (Çok yakın!)"
        elif fark <= 10:
            ipucu += "  ♨️ (Isınıyorsun)"
        print("  " + ipucu)
    else:
        # for döngüsü break olmadan bittiyse: hiç bilemedin
        print(f"  😩 'Hakların bitti! {sinav_sayisi} şınav çekecektim. Şimdi sen 10 tane çek!'")

    tekrar = input("\n🔁 Bir set daha? (e/h): ").strip().lower()
    if tekrar != "e":
        break

print("\n" + "=" * 40)
print(f"📊 Toplam oyun: {oyun_sayisi}")
if en_iyi_skor:
    print(f"🏆 En iyi skorun: {en_iyi_skor}. denemede")
print("💪 Kaan Hoca: 'Yarın bacak günü, kaçma!'")
