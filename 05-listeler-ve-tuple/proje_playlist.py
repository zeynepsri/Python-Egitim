"""
🛠️ Dünya 05 Projesi: Pito'nun Playlist Yöneticisi 🎧

Her şarkı bir tuple: (ad, sanatçı, süre_saniye)
Playlist ise bu tuple'lardan oluşan bir liste.

Özellikler: ekle, sil, taşı, karıştır, sırala, şimdi çalıyor / sonraki şarkı

Bu dünyada öğrendiklerin: liste metotları, tuple, unpacking, indeksleme,
sum/len, döngüyle gezme
(Şarkılar hayal ürünüdür 🎵)
"""
import random

playlist = [
    ("Yağmur Sonrası", "Lodos", 215),
    ("Gece Otobüsü", "Son Durak", 187),
    ("Kadıköy Rüzgarı", "Vapur", 242),
]
calan = 0   # Şu an çalan şarkının sırası

MENU = """
══════ 🎧 PİTO PLAYLIST ══════
 1 📃 Listele    2 ➕ Ekle
 3 ❌ Sil        4 ↕️  Taşı
 5 🔀 Karıştır   6 🔤 Sırala
 7 ⏭️  Sonraki    0 🚪 Çıkış
══════════════════════════════"""


def sure_yaz(saniye):
    return f"{saniye // 60}:{saniye % 60:02d}"


while True:
    # --- Şimdi çalıyor ekranı ---
    if playlist:
        ad, sanatci, sure = playlist[calan]
        print(f"\n♪ ŞİMDİ ÇALIYOR: {ad} - {sanatci} [{sure_yaz(sure)}]")
    print(MENU)
    secim = input("Seçim: ").strip()

    if secim == "1":
        if not playlist:
            print("📭 Playlist boş.")
            continue
        print()
        for no, (ad, sanatci, sure) in enumerate(playlist, start=1):
            isaret = "▶️" if no - 1 == calan else "  "
            print(f"{isaret} {no:>2}. {ad:<20} {sanatci:<12} {sure_yaz(sure)}")
        toplam = sum(sarki[2] for sarki in playlist)
        print(f"\n   {len(playlist)} şarkı · toplam {sure_yaz(toplam)}")

    elif secim == "2":
        ad = input("Şarkı adı: ").strip()
        sanatci = input("Sanatçı: ").strip() or "Bilinmeyen"
        sure_metni = input("Süre (dk:sn, örn 3:25): ").strip()
        dakika, saniye = sure_metni.split(":")
        playlist.append((ad, sanatci, int(dakika) * 60 + int(saniye)))
        print(f"✅ '{ad}' sona eklendi.")

    elif secim == "3":
        no = int(input("Silinecek şarkının numarası: "))
        if 1 <= no <= len(playlist):
            silinen = playlist.pop(no - 1)
            print(f"❌ '{silinen[0]}' silindi.")
            if calan >= len(playlist):
                calan = 0
        else:
            print("🤔 Böyle bir numara yok.")

    elif secim == "4":
        nereden = int(input("Hangi şarkı (no): ")) - 1
        nereye = int(input("Kaçıncı sıraya: ")) - 1
        if 0 <= nereden < len(playlist):
            sarki = playlist.pop(nereden)
            playlist.insert(nereye, sarki)
            print(f"↕️ '{sarki[0]}' {nereye + 1}. sıraya taşındı.")

    elif secim == "5":
        random.shuffle(playlist)
        calan = 0
        print("🔀 Karıştırıldı! Sürprizlere hazır ol.")

    elif secim == "6":
        neye_gore = input("Neye göre? (ad/sure): ").strip()
        if neye_gore == "sure":
            playlist.sort(key=lambda sarki: sarki[2])   # lambda'yı Dünya 07'de göreceğiz
        else:
            playlist.sort()                             # Tuple'lar ilk elemana göre sıralanır
        calan = 0
        print("🔤 Sıralandı.")

    elif secim == "7":
        if playlist:
            calan = (calan + 1) % len(playlist)         # Sona gelince başa dön (%)
            print("⏭️ Sonraki şarkıya geçildi.")

    elif secim == "0":
        print("🎵 Müzik susmasın! Görüşürüz 👋")
        break

    else:
        print("🤔 Geçersiz seçim.")
