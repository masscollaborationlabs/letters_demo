# 29 harflik Türkiye Türkçesi alfabesi
TURKCE_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"

# Türkçe sıralama için her harfe 0'dan 28'e kadar sıra numarası atanır
HARF_SIRASI = {}
for indeks in range(len(TURKCE_ALFABE)):
    HARF_SIRASI[TURKCE_ALFABE[indeks]] = indeks


def sozde_rastgele_sayi(tohum, ust_sinir):
    """
    'random' modülü olmadan Linear Congruential Generator (LCG)
    formülüyle 0 ile ust_sinir (dahil) arasında sayı üretir.
    """
    yeni_tohum = (1664525 * tohum + 1013904223) % (2**32)
    rastgele_indeks = yeni_tohum % (ust_sinir + 1)
    return yeni_tohum, rastgele_indeks


def fisher_yates_karistir(liste, tohum):
    """
    random.shuffle() kullanmadan Fisher-Yates algoritması ile
    listeyi kendi içinde (in-place) karıştırır.
    """
    n = len(liste)
    for i in range(n - 1, 0, -1):
        tohum, j = sozde_rastgele_sayi(tohum, i)
        liste[i], liste[j] = liste[j], liste[i]
    return tohum


def quick_sort_turkce(liste):
    """
    sort() veya sorted() kullanmadan Quick Sort (Hızlı Sıralama)
    algoritması ile harfleri Türkçe alfabe sırasına dizer.
    """
    if len(liste) <= 1:
        return liste

    pivot = liste[len(liste) // 2]
    pivot_degeri = HARF_SIRASI[pivot]

    kucukler = []
    esitler = []
    buyukler = []

    for harf in liste:
        harf_degeri = HARF_SIRASI[harf]
        if harf_degeri < pivot_degeri:
            kucukler.append(harf)
        elif harf_degeri > pivot_degeri:
            buyukler.append(harf)
        else:
            esitler.append(harf)

    return quick_sort_turkce(kucukler) + esitler + quick_sort_turkce(buyukler)


def gecikme_yap(iterasyon=15_000_000):
    """
    'time' modülü olmadan işlemci döngüsüyle (busy-wait)
    çıktının okunabilmesi için kısa bir bekleme sağlar.
    """
    sayac = 0
    while sayac < iterasyon:
        sayac += 1


def alfabe_dongusu():
    harfler = list(TURKCE_ALFABE)
    tur = 1
    # Başlangıç tohumu (seed) olarak nesnenin bellek adresinden faydalanılır
    tohum = id(harfler)

    print("Saf Python döngüsü başladı. Durdurmak için Ctrl+C tuşlarına basın.\n")

    try:
        while True:
            print(f"--- {tur}. Tur ---")

            # 1. Adım: Sıfırdan yazılan Fisher-Yates ile karıştır
            tohum = fisher_yates_karistir(harfler, tohum)
            print("Karışık : " + "".join(harfler))

            # 2. Adım: Sıfırdan yazılan Quick Sort ile sırala
            harfler = quick_sort_turkce(harfler)
            print("Sıralı  : " + "".join(harfler) + "\n")

            tur += 1
            gecikme_yap()

    except KeyboardInterrupt:
        print("\nProgram kullanıcı tarafından sonlandırıldı.")


if __name__ == "__main__":
    alfabe_dongusu()

