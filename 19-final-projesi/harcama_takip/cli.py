"""Komut satırı arayüzü (sunum katmanı)."""
from __future__ import annotations

import argparse
import json
import logging
import sys
from datetime import date
from pathlib import Path

from .depo import depo_olustur
from .modeller import Kategori
from .servis import HarcamaServisi

VERI_KLASORU = Path.home() / ".harcama_takip"
BUTCE_DOSYASI = "butceler.json"


def _cubuk(oran: float, genislik: int = 20) -> str:
    dolu = min(genislik, int(oran * genislik))
    return "█" * dolu + "░" * (genislik - dolu)


def parser_olustur() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="harcama", description="💰 Kişisel harcama takip uygulaması")
    p.add_argument("--depo", choices=["json", "sqlite"], default="json", help="Veri saklama türü")
    p.add_argument("--klasor", type=Path, default=VERI_KLASORU, help="Veri klasörü")
    p.add_argument("-v", "--verbose", action="store_true")
    alt = p.add_subparsers(dest="komut", required=True)

    e = alt.add_parser("ekle", help="Yeni harcama ekle")
    e.add_argument("tutar", type=float)
    e.add_argument("kategori", help=", ".join(k.value for k in Kategori))
    e.add_argument("aciklama", nargs="?", default="")
    e.add_argument("--tarih", help="YYYY-AA-GG (varsayılan: bugün)")

    l = alt.add_parser("listele", help="Harcamaları listele")
    l.add_argument("--ay", help="YYYY-AA")
    l.add_argument("--kategori")
    l.add_argument("--min", type=float, dest="min_tutar")

    s = alt.add_parser("sil", help="Harcama sil")
    s.add_argument("id", type=int)

    r = alt.add_parser("rapor", help="Aylık rapor")
    r.add_argument("--ay", default=date.today().strftime("%Y-%m"))

    b = alt.add_parser("butce", help="Bütçe belirle veya durumunu gör")
    b.add_argument("kategori", nargs="?")
    b.add_argument("limit", nargs="?", type=float)

    d = alt.add_parser("disa-aktar", help="CSV'ye aktar")
    d.add_argument("dosya", type=Path)
    d.add_argument("--ay")

    alt.add_parser("ornek-veri", help="Deneme için örnek harcamalar ekle")
    return p


# ---------- Komutlar ----------
def komut_listele(servis: HarcamaServisi, args) -> None:
    harcamalar = servis.filtrele(args.ay, args.kategori, args.min_tutar)
    if not harcamalar:
        print("Kayıt bulunamadı.")
        return
    print(f"{'ID':>4}  {'Tarih':<10}  {'Kategori':<9}  {'Tutar':>10}  Açıklama")
    print("─" * 60)
    for h in harcamalar:
        print(f"{h.id:>4}  {h.tarih}  {h.kategori.value:<9}  {h.tutar:>10,.2f}  {h.aciklama}")
    print("─" * 60)
    print(f"{'TOPLAM':>27}  {servis.toplam(harcamalar):>10,.2f} TL")


def komut_rapor(servis: HarcamaServisi, args) -> None:
    toplamlar = servis.kategori_toplamlari(args.ay)
    genel = sum(toplamlar.values())
    print(f"\n📊 {args.ay} Raporu | Toplam: {genel:,.2f} TL\n")
    if not toplamlar:
        print("Bu ay için harcama yok.")
        return
    for kategori, tutar in toplamlar.items():
        oran = tutar / genel
        print(f"  {kategori.value:<9} {_cubuk(oran)} {tutar:>10,.2f} TL  %{oran * 100:4.1f}")

    print("\n🔝 En büyük 3 harcama:")
    for h in servis.en_buyuk_harcamalar(3, args.ay):
        print(f"  {h.tarih}  {h.tutar:>9,.2f} TL  {h.aciklama or h.kategori.value}")

    aylik = servis.aylik_toplamlar()
    if len(aylik) > 1:
        print("\n📅 Aylık trend:")
        en_cok = max(aylik.values())
        for ay, t in aylik.items():
            print(f"  {ay}  {_cubuk(t / en_cok, 30)} {t:>10,.2f}")


def komut_butce(servis: HarcamaServisi, args, butce_yolu: Path) -> None:
    if args.kategori and args.limit:
        servis.butce_belirle(args.kategori, args.limit)
        veri = {k.value: v for k, v in servis.butceler.items()}
        butce_yolu.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"✅ {args.kategori} için aylık bütçe: {args.limit:,.2f} TL")
        return
    durumlar = servis.butce_durumu()
    if not durumlar:
        print("Henüz bütçe belirlenmedi. Örnek: harcama butce market 5000")
        return
    print(f"\n🎯 Bütçe durumu ({date.today():%Y-%m})")
    for d in durumlar:
        isaret = "🔴" if d.asildi_mi else ("🟡" if d.yuzde >= 80 else "🟢")
        print(f"  {isaret} {d.kategori.value:<9} {_cubuk(d.yuzde / 100)} "
              f"{d.harcanan:>9,.2f} / {d.limit:,.2f} TL  (kalan: {d.kalan:,.2f})")


def komut_ornek_veri(servis: HarcamaServisi) -> None:
    bugun = date.today()
    onceki_ay = date(bugun.year - (bugun.month == 1), (bugun.month - 2) % 12 + 1, 15)
    ornekler = [
        (1850.40, "market", "Haftalık alışveriş", bugun.replace(day=2)),
        (750, "ulaşım", "İstanbulkart", bugun.replace(day=3)),
        (1200, "fatura", "Elektrik + su", bugun.replace(day=5)),
        (450, "eğlence", "Sinema", bugun.replace(day=7)),
        (920.75, "market", "Market", bugun.replace(day=9)),
        (2500, "eğitim", "Online kurs", bugun.replace(day=10)),
        (15000, "kira", "Bu ayın kirası", bugun.replace(day=1)),
        (14000, "kira", "Önceki ay kirası", onceki_ay),
        (2100, "market", "Önceki ay market", onceki_ay),
    ]
    for tutar, kat, aciklama, tarih in ornekler:
        servis.ekle(tutar, kat, aciklama, tarih)
    print(f"✅ {len(ornekler)} örnek harcama eklendi.")


def main(argv: list[str] | None = None) -> int:
    args = parser_olustur().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

    depo = depo_olustur(args.depo, args.klasor)
    servis = HarcamaServisi(depo)
    butce_yolu = args.klasor / BUTCE_DOSYASI
    if butce_yolu.exists():
        for kat, limit in json.loads(butce_yolu.read_text(encoding="utf-8")).items():
            servis.butce_belirle(kat, limit)

    try:
        match args.komut:
            case "ekle":
                h = servis.ekle(args.tutar, args.kategori, args.aciklama, args.tarih)
                print(f"✅ #{h.id} {h.tutar:,.2f} TL ({h.kategori.value}) eklendi.")
            case "listele":
                komut_listele(servis, args)
            case "sil":
                print("🗑️  Silindi." if servis.sil(args.id) else "❌ Kayıt bulunamadı.")
            case "rapor":
                komut_rapor(servis, args)
            case "butce":
                komut_butce(servis, args, butce_yolu)
            case "disa-aktar":
                adet = servis.csv_aktar(args.dosya, args.ay)
                print(f"📤 {adet} kayıt {args.dosya} dosyasına aktarıldı.")
            case "ornek-veri":
                komut_ornek_veri(servis)
    except ValueError as hata:
        print(f"❌ {hata}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
