"""📮 Dünya 18: Postane (Web API). İnternet bağlantısı gerektirir.

Kullanılan ücretsiz API: https://jsonplaceholder.typicode.com
"""
import requests

TABAN_URL = "https://jsonplaceholder.typicode.com"


def gonderileri_getir(kullanici_id):
    yanit = requests.get(f"{TABAN_URL}/posts", params={"userId": kullanici_id}, timeout=10)
    yanit.raise_for_status()
    return yanit.json()


def gonderi_olustur(baslik, icerik, kullanici_id):
    yanit = requests.post(
        f"{TABAN_URL}/posts",
        json={"title": baslik, "body": icerik, "userId": kullanici_id},
        timeout=10,
    )
    yanit.raise_for_status()
    return yanit.status_code, yanit.json()


def main():
    print("📮 SİRKECİ BÜYÜK POSTANESİ\n")
    try:
        # --- GET: "Bana bilgi gönderir misiniz?" ---
        gonderiler = gonderileri_getir(1)
        print(f"1 numaralı kullanıcının {len(gonderiler)} gönderisi var. İlk 3 başlık:")
        for g in gonderiler[:3]:
            print("  -", g["title"])

        # --- Tek kayıt ve yanıt detayları ---
        yanit = requests.get(f"{TABAN_URL}/users/1", timeout=10)
        print("\nDurum kodu:", yanit.status_code)
        print("İçerik tipi:", yanit.headers.get("Content-Type"))
        kullanici = yanit.json()
        print(f"Kullanıcı: {kullanici['name']} | Şehir: {kullanici['address']['city']}")

        # --- POST: "Formumu gönderiyorum" ---
        kod, yeni = gonderi_olustur("Merhaba API", "Python'dan gönderildi", 1)
        print(f"\nPOST durum kodu: {kod} | Oluşan kayıt: {yeni}")

        # --- 404: "Bu adreste kimse yok" ---
        yanit = requests.get(f"{TABAN_URL}/posts/99999", timeout=10)
        yanit.raise_for_status()

    except requests.exceptions.HTTPError as hata:
        print(f"\n🏷️ Kötü damga yakalandı: {hata.response.status_code} (adreste kimse yok 🏚️)")
    except requests.exceptions.ConnectionError:
        print("📡 Postaneye ulaşılamadı: internet bağlantını kontrol et.")
    except requests.exceptions.Timeout:
        print("⏰ Karşı taraf zamanında cevap vermedi.")


if __name__ == "__main__":
    main()
