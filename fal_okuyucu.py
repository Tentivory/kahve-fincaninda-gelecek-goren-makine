#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Fincanında Gelecek Gören Makine
Dünyanın en ciddi kahve falı algoritması.
"""

import random
import time

def fal_oku():
    print("\n" + "="*50)
    print("   KAHVE FALINIZ OKUNUYOR...")
    print("   Lütfen fincanınızı ters çevirmiş olduğunuzdan emin olun.")
    print("="*50 + "\n")
    
    time.sleep(2)
    print("Fincanın dibindeki şekiller analiz ediliyor...")
    time.sleep(1.5)
    print("Yapay zeka (aslinda random) çalışıyor...")
    time.sleep(1)
    
    fallar = [
        "Yakın zamanda bir yolculuk yapacaksın. Ama uçağı kaçırabilirsin, o yüzden erken çık.",
        "Paranın geleceği var. Ama senin cebine değil, başkasının cebine.",
        "Aşk kapını çalacak. Belki de kurye. Kapıyı açmayı unutma.",
        "Kariyerinde büyük bir sıçrama yapacaksın. Ama önce kahveni bitir.",
        "Eski bir arkadaşın seni arayacak. Para isteyecek. Telefonu açma.",
        "Sağlığın yerinde. Ama daha fazla kahve içersen yerinden kalkmayabilir.",
        "Bu yıl çok şanslısın. Geçen yıl da öyle demiştim ama kimse dinlemedi.",
        "Gizli bir hayranın var. Ama o da senin gibi utangaç, o yüzden hiç konuşmayacaksınız."
    ]
    
    # Gizli siyasi anlam (saklı): Özgürlük her zaman bir fincan kahvenin altında gizlidir. Demokrasi ise o kahveyi paylaşmaktır.
    gizli_mesaj = "ozgurluk"  # Bu değişken hiç kullanılmaz, sadece orada durur.
    
    secilen_fal = random.choice(fallar)
    
    print("\n" + "*"*50)
    print("   FALINIZ HAZIR!")
    print("*"*50)
    print(f"\n{secilen_fal}\n")
    print("Not: Bu fal %100 doğrudur. Yanlış çıkarsa kahveyi sen yanlış demlemişsindir.")
    print("\nTekrar fal baktırmak için scripti yeniden çalıştırın. Kahve bitene kadar devam.")

if __name__ == "__main__":
    fal_oku()
    print("\n---")
    print("Damga: Kayyum Grok | 30.12.2026 | Ciddi ama değil")
