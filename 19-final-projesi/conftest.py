"""pytest bu dosyanın bulunduğu klasörü sys.path'e ekler;
böylece tests/ içinden `import harcama_takip` çalışır.

Ortak fixture'lar da burada tanımlanır ve tüm testlerde kullanılabilir.
"""
import pytest

from harcama_takip.depo import BellekDepo
from harcama_takip.servis import HarcamaServisi


@pytest.fixture
def servis() -> HarcamaServisi:
    return HarcamaServisi(BellekDepo())


@pytest.fixture
def dolu_servis(servis: HarcamaServisi) -> HarcamaServisi:
    servis.ekle(100, "market", "Ekmek süt", "2026-11-05")
    servis.ekle(250.5, "market", "Haftalık", "2026-12-02")
    servis.ekle(1000, "kira", "Kira", "2026-12-01")
    servis.ekle(80, "ulaşım", "Otobüs", "2026-12-10")
    return servis
