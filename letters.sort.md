# Türkiye Türkçesi Alfabesi Karıştırma ve Sıralama (Python)

Türkiye Türkçesi alfabesindeki 29 harfi sürekli karıştırıp alfabetik sıraya dizen ve kullanıcı durdurana kadar başa saran Python programını harici bir kütüphane kullanmadan hazırlayabilirsiniz.

Python'ın standart `sorted()` fonksiyonu Unicode tablosuna göre sıralama yaptığı için Türkçe karakterleri (`ç, ğ, ı, ö, ş, ü`) alfabenin en sonuna atar. Bunu çözmek için her harfe kendi alfabe indeksini veren özel bir sıralama anahtarı (`key`) tanımlamak gerekir.

## Python Kodu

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

## Nasıl Çalışır?

* **`HARF_SIRASI` Sözlüğü**: Her harfi alfabedeki gerçek konumuyla (`a: 0`, `b: 1`, `c: 2`, `ç: 3` ...) eşleştirir. Böylece işletim sisteminin yerel ayarlarından (`locale`) bağımsız olarak her platformda doğru Türkçe sıralama yapılır.
* **`random.shuffle()`**: Liste içindeki harflerin yerini doğrudan değiştirerek karıştırır.
* **`harfler.sort(key=...)`**: Karışık listeyi oluşturulan indeks sözlüğüne göre tekrar alfabetik sıraya koyar.
* **`while True` ve `try-except`**: İşlemin sonsuz döngüde başa sarmasını sağlar ve terminale `Ctrl+C` gönderildiğinde hata mesajı vermeden programı temizce kapatır.

---

## Kullanılan Algoritmalar

Bu kodda **karıştırma için Fisher-Yates (Knuth) algoritması**, **sıralama için ise Timsort algoritması** (güncel Python sürümlerinde geliştirilmiş hali olan **Powersort**) kullanılmıştır.

Python'ın standart kütüphanesindeki hazır fonksiyonlar arka planda C diliyle yazılmış şu algoritmaları çalıştırır:

### 1. Karıştırma Algoritması: Fisher-Yates Shuffle
Kodda kullanılan `random.shuffle(harfler)` fonksiyonu, arka planda **Fisher-Yates (diğer adıyla Knuth) karıştırma algoritmasını** uygular.
* **Çalışma Mantığı:** Listenin son elemanından başa doğru ilerler. Her adımda mevcut indeks ile o indeksten önceki rastgele bir indeksin yerini değiştirir.
* **Verimlilik:** $O(n)$ zaman karmaşıklığına sahiptir ve ekstra bellek alanı ($O(1)$) kullanmadan listeyi kendi içinde (in-place) karıştırır. Her permütasyonun oluşma olasılığı matematiksel olarak eşittir.

### 2. Sıralama Algoritması: Timsort / Powersort
Kodda kullanılan `harfler.sort(...)` metodu, Python'ın yerleşik sıralama motorunu çağırır.
* **Çalışma Mantığı:** **Timsort**, **Merge Sort (Birleştirmeli Sıralama)** ve **Insertion Sort (Eklemeli Sıralama)** algoritmalarının hibrit bir birleşimidir. Veri içindeki halihazırda sıralı küçük blokları ("run" adı verilir) tespit edip bunları birleştirerek çalışır. Python 3.11 sürümünden itibaren birleştirme sırasını daha da optimize eden **Powersort** stratejisi entegre edilmiştir.
* **Verimlilik:** En kötü ve ortalama durumda $O(n \log n)$, veri kısmen sıralıysa en iyi durumda $O(n)$ zaman karmaşıklığıyla çalışır.
