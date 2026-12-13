"""🧰 Pito'nun kendi alet çantası (bir modül!)

ornekler.py bu dosyayı import ediyor.
Bu dosyayı doğrudan da çalıştırabilirsin:  python pito_aletleri.py
"""

KDV_ORANI = 0.20


def kdv_ekle(fiyat, oran=KDV_ORANI):
    """Fiyata KDV ekler."""
    return round(fiyat * (1 + oran), 2)


def selamla(isim):
    return f"🤖 Merhaba {isim}! Bu selam pito_aletleri modülünden geliyor."


def yildizla(metin):
    """Metni yıldız çerçevesine alır."""
    cizgi = "*" * (len(metin) + 4)
    return f"{cizgi}\n* {metin} *\n{cizgi}"


print(f"[pito_aletleri yüklendi, __name__ = {__name__!r}]")

if __name__ == "__main__":
    # Bu blok SADECE "python pito_aletleri.py" ile çalıştırılınca çalışır.
    # Başka bir dosya import edince ÇALIŞMAZ.
    print("🔧 Alet testi yapılıyor...")
    print(kdv_ekle(100))
    print(yildizla("Aletler çalışıyor!"))
