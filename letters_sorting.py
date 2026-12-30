import random
import time

# 29 harflik Türkiye Türkçesi alfabesi
TURKCE_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"

# Türkçe sıralama için her harfe 0'dan 28'e kadar sıra numarası atanır
HARF_SIRASI = {harf: indeks for indeks, harf in enumerate(TURKCE_ALFABE)}


def alfabe_dongusu():
    harfler = list(TURKCE_ALFABE)
    tur = 1

    print("Döngü başladı. Durdurmak için Ctrl+C tuşlarına basın.\n")

    try:
        while True:
            print(f"--- {tur}. Tur ---")

            # 1. Adım: Harfleri rastgele karıştır
            random.shuffle(harfler)
            print("Karışık : " + "".join(harfler))

            # 2. Adım: Türkçe alfabe sırasına göre tekrar diz
            harfler.sort(key=lambda harf: HARF_SIRASI[harf])
            print("Sıralı  : " + "".join(harfler) + "\n")

            tur += 1
            time.sleep(1)  # Çıktının okunabilmesi için 1 saniye bekle

    except KeyboardInterrupt:
        print("\nProgram kullanıcı tarafından sonlandırıldı.")


if __name__ == "__main__":
    alfabe_dongusu()

