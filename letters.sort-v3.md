# Türkiye Türkçesi Alfabesi Karıştırma ve Sıralama (Python)

Türkiye Türkçesi alfabesindeki 29 harfi sürekli karıştırıp alfabetik sıraya dizen ve kullanıcı durdurana kadar başa saran Python programının hem standart kütüphaneli hem de sıfır kütüphaneli (saf Python) sürümleri, algoritma analizleri ve `pip` / `virtualenv` kullanım farkları aşağıdadır.

Python'ın standart `sorted()` fonksiyonu Unicode tablosuna göre sıralama yaptığı için Türkçe karakterleri (`ç, ğ, ı, ö, ş, ü`) alfabenin en sonuna atar. Bunu çözmek için her harfe kendi alfabe indeksini veren özel bir sıralama anahtarı (`key`) tanımlamak gerekir.

---

## 1. Standart Kütüphaneli Sürüm

### Python Kodu

```python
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
```

### Nasıl Çalışır?

* **`HARF_SIRASI` Sözlüğü**: Her harfi alfabedeki gerçek konumuyla (`a: 0`, `b: 1`, `c: 2`, `ç: 3` ...) eşleştirir. Böylece işletim sisteminin yerel ayarlarından (`locale`) bağımsız olarak her platformda doğru Türkçe sıralama yapılır.
* **`random.shuffle()`**: Liste içindeki harflerin yerini doğrudan değiştirerek karıştırır.
* **`harfler.sort(key=...)`**: Karışık listeyi oluşturulan indeks sözlüğüne göre tekrar alfabetik sıraya koyar.
* **`while True` ve `try-except`**: İşlemin sonsuz döngüde başa sarmasını sağlar ve terminale `Ctrl+C` gönderildiğinde hata mesajı vermeden programı temizce kapatır.

### Kullanılan Algoritmalar (Standart Kütüphane)

Bu kodda **karıştırma için Fisher-Yates (Knuth) algoritması**, **sıralama için ise Timsort algoritması** (güncel Python sürümlerinde geliştirilmiş hali olan **Powersort**) kullanılmıştır.

Python'ın standart kütüphanesindeki hazır fonksiyonlar arka planda C diliyle yazılmış şu algoritmaları çalıştırır:

1. **Karıştırma Algoritması: Fisher-Yates Shuffle**
   * **Çalışma Mantığı:** `random.shuffle(harfler)` fonksiyonu listenin son elemanından başa doğru ilerler. Her adımda mevcut indeks ile o indeksten önceki rastgele bir indeksin yerini değiştirir.
   * **Verimlilik:** $O(n)$ zaman karmaşıklığına sahiptir ve ekstra bellek alanı ($O(1)$) kullanmadan listeyi kendi içinde (*in-place*) karıştırır. Her permütasyonun oluşma olasılığı matematiksel olarak eşittir.

2. **Sıralama Algoritması: Timsort / Powersort**
   * **Çalışma Mantığı:** `harfler.sort(...)` metodu arka planda **Merge Sort (Birleştirmeli Sıralama)** ve **Insertion Sort (Eklemeli Sıralama)** algoritmalarının hibrit bir birleşimi olan **Timsort**'u çalıştırır. Veri içindeki halihazırda sıralı küçük blokları (*run*) tespit edip bunları birleştirir. Python 3.11 sürümünden itibaren birleştirme sırasını daha da optimize eden **Powersort** stratejisi entegre edilmiştir.
   * **Verimlilik:** En kötü ve ortalama durumda $O(n \log n)$, veri kısmen sıralıysa en iyi durumda $O(n)$ zaman karmaşıklığıyla çalışır.

---

## 2. Sıfır Kütüphaneli (Saf Python) Sürüm

Hiçbir hazır modül (`random`, `time` veya `.sort()` / `sorted()`) kullanmadan **doğrusal eşlik üreteci (LCG) destekli Fisher-Yates karıştırma** ve **Quick Sort (Hızlı Sıralama)** algoritmalarıyla sıfırdan yazılmış saf Python kodu:

### Saf Python Kodu

```python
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
```

### Kullanılan Algoritmalar ve Bileşen Analizi (Saf Python)

Bu sürümde **sözde rastgele sayı üretimi için Doğrusal Eşlik Üreteci (LCG)**, **karıştırma için Fisher-Yates (Knuth) algoritması** ve **sıralama için 3-Yollu Bölümlemeli Quick Sort (Hızlı Sıralama)** algoritmaları kullanılmıştır:

1. **Sözde Rastgele Sayı Üretimi: Linear Congruential Generator (LCG)**
   * **Fonksiyon:** `sozde_rastgele_sayi`
   * **Çalışma Mantığı:** $X_{n+1} = (a \cdot X_n + c) \pmod m$ matematiksel formülünü kullanır. Kodda *Numerical Recipes* standardı olan $a = 1664525$, $c = 1013904223$ ve $m = 2^{32}$ sabitleri seçilmiştir. Başlangıç tohumu (*seed*) olarak çalışma zamanında bellek adresi üreten `id(harfler)` alınır.
   * **Karmaşıklık:** $O(1)$ zaman ve $O(1)$ bellek karmaşıklığı.

2. **Karıştırma Algoritması: Fisher-Yates (Knuth) Shuffle**
   * **Fonksiyon:** `fisher_yates_karistir`
   * **Çalışma Mantığı:** Dizinin son indeksinden ($n-1$) başlayıp $1$. indekse kadar geriye doğru ilerler. Her adımda mevcut indeks $i$ ile $[0, i]$ aralığında LCG tarafından üretilen rastgele bir $j$ indeksindeki elemanı yer değiştirir.
   * **Karmaşıklık:** $O(n)$ zaman karmaşıklığı ve listeyi kendi içinde (*in-place*) değiştirdiği için $O(1)$ ekstra bellek karmaşıklığı.

3. **Sıralama Algoritması: 3-Yollu Bölümlemeli Quick Sort (3-Way Partitioning)**
   * **Fonksiyon:** `quick_sort_turkce`
   * **Çalışma Mantığı:** Böl ve yönet (*Divide and Conquer*) paradigmasını izler. Ortadaki elemanı **pivot** olarak seçer ve listeyi Türkçe alfabe indekslerine göre üç alt listeye (`kucukler`, `esitler`, `buyukler`) ayırarak özyinelemeli (*recursive*) şekilde birleştirir.
   * **Karmaşıklık:** Ortalama ve en iyi durumda $O(n \log n)$, en kötü durumda $O(n^2)$ zaman karmaşıklığı; yeni alt listeler oluşturulduğu için $O(n)$ bellek karmaşıklığı.

4. **Zamanlama Mekanizması: Busy-Wait (Aktif Bekleme) Döngüsü**
   * **Fonksiyon:** `gecikme_yap`
   * **Çalışma Mantığı:** Bir veri yapısı algoritması olmamakla birlikte, `time` modülü kullanmadan gecikme yaratmak için işlemciyi boş bir sayaç döngüsüyle ($15.000.000$ iterasyon) meşgul eden temel bir kontrol döngüsüdür.

---

## 3. `pip` / `virtualenv` Kullanmadan Geliştirme vs. Sıfır `import` Farkı

`pip` veya sanal ortam (*virtualenv*) kullanmamak ikinci koddaki gibi `import` yasağı anlamına gelmez; sadece üçüncü parti (harici) paketleri kurmamak ve Python'ın kendi yerleşik standart kütüphanesiyle (Stdlib) kod yazmak demektir.

### 1. `pip` / `virtualenv` Olmadan Standart Kütüphane Kullanımı (1. Kod)
Python işletim sistemine kurulduğunda yanında **Standart Kütüphane** (*Python Standard Library*) gelir. `random`, `time`, `os`, `sys`, `math`, `socket` veya `ctypes` gibi modülleri kullanmak için `pip install` yapmanıza veya sanal ortam açmanıza gerek yoktur.
* **Nasıl görünür?** İlk koddaki gibi `import random` ve `import time` satırlarını doğrudan kullanabilirsiniz.
* **Avantajı:** Arka planda C diliyle derlenmiş yüksek performanslı ve güvenli algoritmaları (örneğin işletim sisteminin entropi kaynağını kullanan `random` veya işlemciyi yormadan uyutan `time.sleep`) ekstra kurulum yapmadan doğrudan çalıştırırsınız.

### 2. Sıfır `import` ile Saf Python Kullanımı (2. Kod)
İkinci kod ise standart kütüphaneyi dahi devre dışı bırakıp algoritmaların mantığını ve veri yapılarını doğrudan dilin çekirdek sözdizimiyle (döngüler, listeler, matematiksel operatörler) sıfırdan inşa etme yaklaşımıdır.
* **Ne zaman kullanılır?** Algoritma mantığını öğrenmek, eğitim/sunum yapmak veya standart kütüphanenin kırpıldığı gömülü sistemlerde (*MicroPython* gibi kısıtlı ortamlar) çalışmak için tercih edilir.
* **Pratik farkı:** `time.sleep(1)` işlemciyi işletim sistemine devredip dinlendirirken, ikinci koddaki `while` döngüsü işlemci çekirdeğini %100 meşgul ederek bekletir.

| Özellik | `pip` / `venv` Olmadan (Standart Kütüphane - 1. Kod) | Sıfır Modül / Saf Python (2. Kod) |
| :--- | :--- | :--- |
| **Harici Kurulum (`pip`)** | Gerekmez | Gerekmez |
| **Sanal Ortam (`venv`)** | Gerekmez | Gerekmez |
| **`import` Kullanımı** | Yerleşik modüller (`random`, `time`, `ctypes` vb.) serbesttir | Hiçbir modül `import` edilmez |
| **Performans & Kaynak** | C tabanlı çekirdek fonksiyonlar sayesinde çok hızlı ve düşük kaynak tüketimli | Saf Python döngüleri nedeniyle daha yavaş ve işlemci yoğun |
| **Kendi C/C++/ASM Kütüphanen** | Yerleşik `ctypes` modülü ile kendi derlediğiniz `.so` kütüphanelerini bile `pip` olmadan doğrudan bağlayabilirsiniz | Kullanılmaz |
