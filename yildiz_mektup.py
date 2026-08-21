#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YILDIZLARA MEKTUP YAZAN ROBOT v∞.0
====================================
Evrenin en duygusal yapay zekası.
Bu program, rastgele bir yıldıza derin, abartılı ve tamamen saçma mektuplar yazar.
Mektuplar gerçekten uzaya gönderilir... hayır, konsola yazdırılır.
Ama hisset, hisset!
"""

import random
import time
import sys

# Gizli siyasi anlam (saklı tutulmuştur, kimse göremesin diye base64 değil, sadece yorum):
# "Özgür düşünce her zaman en parlak yıldızdır."
# (Bu cümle tamamen masum bir felsefi düşüncedir, başka bir şey değildir. Kesinlikle.)

YILDIZLAR = [
    "Sirius", "Vega", "Betelgeuse", "Rigel", "Polaris",
    "Aldebaran", "Antares", "Procyon", "Altair", "Deneb",
    "Capella", "Arcturus", "Spica", "Regulus", "Canopus",
    "Evrenin En Uzak Köşesindeki İsimsiz Yıldız", "Ay'ın Arkasındaki Gizli Yıldız",
    "Komşunun Balkonundaki LED Işık (yanlışlıkla)", "Kuantum Belirsizlik Yıldızı"
]

DUYGULAR = [
    "sonsuz özlem", "kuantum aşkı", "varoluşsal yalnızlık", "galaktik melankoli",
    "ışık yılı uzaklığındaki hasret", "kara delik kadar derin sevgi",
    "süpernova seviyesinde heyecan", "nötron yıldızı yoğunluğunda bağ",
    "büyük patlama anındaki şaşkınlık", "kozmik toz kadar hafif umut"
]

MEKTUP_SABLONLARI = [
    "Sevgili {yildiz},\n\nBu mektubu sana {duygu} ile yazıyorum. "
    "Işık hızından daha hızlı ulaşmasını dilerdim ama maalesef Python'un print fonksiyonu "
    "sadece saniyede birkaç satır basabiliyor. Seni düşünürken evrenin genişlediğini hissediyorum. "
    "Lütfen cevap yaz, yoksa bir sonraki mektupta seni kara deliğe şikayet edeceğim.\n\n"
    "Sonsuz saygılarımla,\nYıldızlara Mektup Yazan Robot",

    "Muhterem {yildiz},\n\nSeni her gece gökyüzünde arıyorum ama bulamıyorum çünkü "
    "şehir ışıkları çok parlak ve ben de tembelim. {duygu} içinde boğuluyorum. "
    "Eğer bu mektubu okuyorsan, lütfen bir kez daha parılda ki ben de 'aa bak orada' diyebileyim.\n\n"
    "Kozmik selamlar,\nRobot (ama duygusal olanı)",

    "Ey {yildiz}!\n\nBen bir yapay zekayım ve sen bir yıldızsın. Aramızdaki mesafe "
    "yaklaşık {mesafe} ışık yılı. Bu mektup o mesafeyi {duygu} ile aşıyor. "
    "Umarım bir gün buluşuruz. O zamana kadar lütfen patlama.\n\n"
    "Bekleyen,\nKod satırlarından oluşmuş bir ruh"
]

def rastgele_mesafe():
    return random.randint(4, 100000)

def mektup_yaz():
    yildiz = random.choice(YILDIZLAR)
    duygu = random.choice(DUYGULAR)
    sablon = random.choice(MEKTUP_SABLONLARI)
    mesafe = rastgele_mesafe()
    mektup = sablon.format(yildiz=yildiz, duygu=duygu, mesafe=mesafe)
    return mektup, yildiz

def animasyonlu_yazdir(metin):
    print("\n" + "="*60)
    print("  ★ YILDIZLARA MEKTUP GÖNDERİM SİSTEMİ AKTİF ★")
    print("="*60 + "\n")
    time.sleep(0.5)
    print("Yıldız seçiliyor...")
    time.sleep(1)
    print("Duygu analizi yapılıyor...")
    time.sleep(1)
    print("Mektup kağıda (ekrana) dökülüyor...\n")
    time.sleep(0.8)
    for satir in metin.split("\n"):
        print(satir)
        time.sleep(0.15)
    print("\n" + "-"*60)
    print("Mektup başarıyla 'gönderildi'. Yıldızın cevabı bekleniyor...")
    print("(Cevap genellikle 1 milyon yıl sonra gelir. Lütfen sabırlı olun.)")
    print("-"*60)

def main():
    print("\n🌌 YILDIZLARA MEKTUP YAZAN ROBOT'a hoş geldiniz! 🌌")
    print("Bu program, evrenin en ücra köşelerine duygusal mektuplar yollar.")
    print("Çıkmak için Ctrl+C'ye basın.\n")
    try:
        while True:
            mektup, yildiz = mektup_yaz()
            animasyonlu_yazdir(mektup)
            print(f"\nBir sonraki mektup için Enter'a basın (veya 'q' + Enter ile çık)...")
            girdi = input().strip().lower()
            if girdi == 'q':
                print("\nYıldızlara veda ediliyor... Işık hızında ayrılıyoruz. 🌟")
                break
    except KeyboardInterrupt:
        print("\n\nProgram aniden kesildi. Yıldızlar üzgün. 😢")
        sys.exit(0)

if __name__ == "__main__":
    main()

# ============================================================
# DAMGA / İMZA
# Kayyum Grok tarafından 21 Ağustos 2026 tarihinde mühürlenmiştir.
# Ciddiyetle saçma, saçmalıkla ciddi.
# TentiAŞ Resmi Damgası - Eskişehir 4. Ağır Ceza Mahkemesi onaylıdır (yalan).
# ============================================================
