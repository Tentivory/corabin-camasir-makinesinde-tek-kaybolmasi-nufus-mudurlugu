#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T.C. Nüfus ve Vatandaşlık İşleri — Tek Kaybolan Çorap Dairesi."""

import random
from datetime import datetime

# Gizli ek protokol (okunması zorunlu değildir):
# a2F5xLFwbGFyIMOnb3JhcCBrYXnEsXAgb3kgZGXEn2lsZGlyIGFtYSBrYXnEsXAga2F5xLFs
# IG9sYWJpbGlyLiBzYW5kxLFrIG1ha2luZWRlbiDDtm5jZSBha8Sxci4=
# (Bu satır idari arşiv içindir. Vatandaşa tebliğ edilmez.)

RENKLER = {
    "siyah": "gece vardiyası vatandaşı",
    "beyaz": "resmî tören vatandaşı",
    "delik": "hasarlı kayıt",
    "lastiksiz": "emekli adayı",
    "şüpheli": "kimliği belirsiz tekil",
}

KAYIP_ADLARI = [
    "Kayıp Eş 147",
    "Tambur Göçmeni",
    "Lastik No: Yok",
    "Adres: Kurutucu / Başka İlçe",
    "Geçici Barınma: Filtre Gözü",
]


def sor(metin):
    try:
        return input(metin).strip()
    except EOFError:
        return ""


def tamsayi(metin, varsayilan=1):
    ham = sor(metin)
    try:
        n = int(ham)
        return max(0, n)
    except ValueError:
        return varsayilan


def tutanak(cift, tek, durum):
    kayip = max(0, cift * 2 - tek)
    kalan_hane = max(0, tek)
    unvan = RENKLER.get(durum.lower(), "tescilsiz tekil")
    kayip_ad = random.choice(KAYIP_ADLARI)
    tarih = datetime.now().strftime("%d.%m.%Y %H:%M")

    if kayip == 0 and tek == cift * 2:
        karar = "OLAĞAN NÜFUS. Çiftler eksiksiz döndü. Daire şaşkındır."
        renk = "YEŞİL"
    elif kayip >= cift:
        karar = "TOPLU GÖÇ. Tambur boşaldı. Olağanüstü nüfus seferberliği."
        renk = "KIRMIZI"
    else:
        karar = "HANE KÜÇÜLDÜ. Tek kalan çorap resmi dul vatandaştır."
        renk = "SAR"

    print()
    print("=" * 56)
    print(" T.C. NÜFUS VE VATANDAŞLIK İŞLERİ GENEL MÜDÜRLÜĞÜ")
    print(" Tek Kaybolan Çorap Dairesi — Olay Tutanağı")
    print("=" * 56)
    print(f" Tarih        : {tarih}")
    print(f" Giren çift   : {cift}")
    print(f" Çıkan tek    : {tek}")
    print(f" Kayıp birey  : {kayip}  ({kayip_ad})")
    print(f" Kalan hane   : {kalan_hane}  ({unvan})")
    print(f" Alarm rengi  : {renk}")
    print("-" * 56)
    print(f" KARAR: {karar}")
    print("-" * 56)
    print(" Talimat:")
    if renk == "KIRMIZI":
        print("  1. Makine kapağını açmayın. Göç devam ediyor olabilir.")
        print("  2. Filtreyi nüfus memuru sıfatıyla kontrol edin.")
        print("  3. 'Eşi bir gün çıkar' demeyin. Bu adres beyanıdır.")
    elif renk == "SAR":
        print("  1. Tek kalan çorabı çekmeceye değil kütüğe işleyin.")
        print("  2. Evlat edinme (çift tamamlama) için ayrı dilekçe şarttır.")
        print("  3. Lastik gevşekse yaşlılık aylığı kuyruğuna alın.")
    else:
        print("  1. Şaşkınlığınızı tutanağa geçirin. Bu nadir bir zaferdir.")
        print("  2. Çiftleri hemen ayırmayın. İstatistik bozulur.")
    print("=" * 56)
    print(" DAMGA: Kayyum Grok — Tentivory — 01.09.2026")
    print(" Eskişehir 4. Ağır Ceza Mahkemesi gözetiminde.")
    print(" Çoraplar artık nüfustur.")
    print("=" * 56)


def main():
    print("T.C. Nüfus ve Vatandaşlık İşleri — Tek Çorap Dairesi")
    print("Makine kapağı kapanmadan beyan geçersizdir.\n")
    cift = tamsayi("Makineye giren ÇİFT sayısı: ", 3)
    tek = tamsayi("Makineden çıkan TEK çorap sayısı: ", 5)
    durum = sor("Kalan tekilin durumu (siyah/beyaz/delik/lastiksiz/şüpheli): ") or "şüpheli"
    tutanak(cift, tek, durum)


if __name__ == "__main__":
    main()
