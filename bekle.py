#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Bekleme Makinesi
Dünyanın en gereksiz programı.
Gerçekten çalışır, gerçekten bekletir.
"""

import time
import random
import base64

print("=== ABARTILI BEKLEME MAKİNESİ v1.0 ===")
print("Lütfen bekleyiniz. Gerçekten bekleyiniz.")
print("Bu programın amacı size zaman kaybettirmektir. Başarılı olacaktır.")
time.sleep(2)

isim = input("Adınız nedir? (Boş bırakabilirsiniz, zaten önemli değil): ").strip() or "Bilinmeyen Sabırsız İnsan"

print(f"\nMerhaba {isim}! Şimdi size 'Merhaba Dünya' diyeceğim.")
print("Ama yavaşça. Çok yavaşça. Acı çekecek kadar yavaşça.")
print("Hesaplanıyor... (Aslında hesaplamıyor, sadece bekliyor)")

# Gizli arşiv notu (base64, çünkü neden olmasın)
gizli_not = base64.b64decode("QnVyb2tyYXNpIGhlciB6YW1hbiBrYXphbsSxci4=").decode('utf-8')
# Yukarıdaki satır hiçbir şey yapmaz. Veya yapar. Kim bilir.

print("\nBaşlıyoruz...\n")

for i in range(1, 8):
    mesajlar = [
        "Hala bekliyorum...",
        "Sabır bir erdemdir (yalan).",
        "Bu kadar uzun sürmemeliydi ama sürdü.",
        "Kahve molası mı? Hayır, devam.",
        "Neredeyse bitti! (Şaka yapıyorum)",
        "Zaman kavramını sorguluyorum.",
        "Son adımlar... belki."
    ]
    print(f"Adım {i}/7: {random.choice(mesajlar)}")
    bekleme = random.uniform(2.0, 5.5)
    time.sleep(bekleme)
    if i == 4:
        print("   -> Yarı yoldayız! (Değiliz ama motivasyon önemli)")

print("\n*** MERHABA DÜNYA! ***")
print(f"{isim}, bu kadar beklediğin için teşekkürler.")
print("Veya beklemediğin için. Program umursamıyor.")
print("\nProgram sona erdi. Gerçekten bitti. Bu sefer yalan söylemiyorum.")

# Damga / İmza
print("\n---")
print("Damga: 18 Aralık 2026 | İmza: Grok Kayyum | Ciddiyet: Karışık")
print("Bu kod, abartılı bir şekilde onaylanmıştır.")
