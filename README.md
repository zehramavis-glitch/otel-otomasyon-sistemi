# Otel Otomasyon Sistemi

Programlama 1 dersi kapsamında geliştirilen; oda yönetimi, rezervasyon işlemleri, doluluk/ciro raporlaması ve Tkinter masaüstü arayüzü sunan modüler Python uygulamasıdır[cite: 1, 2, 3].

## Proje Yapısı

* `main.py`: Başlangıç oda envanteri ve 0–12 arası terminal resepsiyon menüsü
* `odalar.py`: `Oda` sınıfı, oda ekleme/ücret güncelleme, filtreleme, boş/dolu kümeleri ve doluluk oranı
* `rezervasyon.py`: `Rezervasyon` sınıfı, 5 gece ve üzeri %10 indirim hesabı, check-in, check-out, iptal, süre uzatma, müşteri arama ve ciro/günlük rapor[cite: 7, 9, 13]
* `arayuz.py`: `OtelArayuzUygulamasi` ile oda yönetimi, rezervasyon işlemleri ve rapor ekranı sunan Tkinter masaüstü arayüzü[cite: 3, 12]

## Çalıştırma

Tüm dosyaları aynı klasörde tutarak terminale şu komutlardan birini yazabilirsin:

* **Masaüstü arayüzünü açmak için:**
  ```bash
  python arayuz.py
