"""👨‍🍳 Dünya 15: Jüri Masası (Type Hints). Testler için: test_gorev_listesi.py"""

print("👨‍🍳 ŞEF ÖMER'İN JÜRİ MASASI\n")
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import TypedDict


# --- Temel tip ipuçları ---
def selamla(isim: str, tekrar: int = 1) -> str:
    return " ".join([f"Merhaba {isim}!"] * tekrar)


def ortalama(sayilar: list[float]) -> float | None:
    if not sayilar:
        return None
    return sum(sayilar) / len(sayilar)


def uygula(fonk: Callable[[int], int], degerler: list[int]) -> list[int]:
    return [fonk(d) for d in degerler]


def cift_sayilar(limit: int) -> Iterator[int]:
    for i in range(0, limit, 2):
        yield i


print(selamla("Ayşe", 2))
print(ortalama([70.0, 80.5, 90.0]), ortalama([]))
print(uygula(lambda x: x * 10, [1, 2, 3]))
print(list(cift_sayilar(10)))


# --- TypedDict: sözlüklerin yapısını tanımlama ---
class KullaniciDict(TypedDict):
    isim: str
    yas: int
    aktif: bool


def kullanici_ozeti(k: KullaniciDict) -> str:
    return f"{k['isim']} ({k['yas']}) - {'aktif' if k['aktif'] else 'pasif'}"


print(kullanici_ozeti({"isim": "Ali", "yas": 30, "aktif": True}))


# --- dataclass + type hints ---
@dataclass
class Urun:
    ad: str
    fiyat: float
    adet: int = 1

    def toplam(self) -> float:
        return self.fiyat * self.adet


sepet: list[Urun] = [Urun("Kalem", 15.5, 3), Urun("Defter", 40)]
print("Sepet toplamı:", sum(u.toplam() for u in sepet))

# --- Tip ipuçları çalışma zamanında kontrol edilmez! ---
print(selamla(123))  # type: ignore  # Çalışır ama mypy hata verir

# --- Fonksiyonun tip bilgilerine erişim ---
print(selamla.__annotations__)


# --- Basit assert testleri ---
def asal_mi(n: int) -> bool:
    if n < 2:
        return False
    return all(n % i for i in range(2, int(n ** 0.5) + 1))


assert asal_mi(2)
assert asal_mi(17)
assert not asal_mi(1)
assert not asal_mi(15)
print("✅ Jüri tüm tabakları onayladı! (Tüm assert'ler geçti)")
