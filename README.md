# Otel Otomasyon Sistemi

Programlama 1 dersi kapsamında geliştirilen; oda yönetimi, rezervasyon işlemleri, doluluk/ciro raporlaması ve Tkinter masaüstü arayüzü sunan modüler Python uygulamasıdır[cite: 1, 2, 3].

## Projenin Amacı

Otel resepsiyon süreçlerindeki manuel kayıt karmaşasını, oda çakışmalarını, indirim/süre uzatma hesaplama hatalarını ve doluluk/ciro verilerine anlık erişememe sorununu gidermek amacıyla geliştirilmiştir[cite: 2, 6, 7]. Hem terminal menüsü hem de Tkinter masaüstü arayüzü üzerinden oda ve rezervasyon işlemlerini tek merkezden, doğrulama ve durum korumasıyla yönetmeyi hedefler[cite: 2, 3, 10, 12].

## Ekip ve Görev Dağılımı

* **Melek:** Oda (`odalar.py`) ve rezervasyon (`rezervasyon.py`) modüllerinin geliştirilmesi, fiyatlandırma/indirim mantığı ve raporlama akışı
* **Zehra:** Ana akış ve terminal menüsü (`main.py`) düzenlemeleri ile proje entegrasyonu
* **Nisa:** Tkinter tabanlı masaüstü kullanıcı arayüzü (`arayuz.py`) ekran ve işlem yapısı

## Proje Yapısı

* `main.py`: Başlangıç oda envanteri ve terminal resepsiyon menüsü[cite: 3, 5]
* `odalar.py`: Oda sınıfı, oda ekleme/ücret güncelleme, filtreleme, boş/dolu kümeleri ve doluluk oranı[cite: 3, 5, 15]
* `rezervasyon.py`: Rezervasyon sınıfı, 5 gece ve üzeri %10 indirim hesabı, check-in, check-out, iptal, süre uzatma, müşteri arama ve ciro/günlük rapor[cite: 3, 7, 9, 13]
* `arayuz.py`: Oda yönetimi, rezervasyon işlemleri ve rapor ekranı sunan Tkinter masaüstü arayüzü[cite: 3, 12]

## Arayüz Ekran Görüntüsü

> **Arayüz Görseli:** Aşağıdaki görsel yolunu kendi ekran görüntüsü dosyanla (örneğin `arayuz-ss.png`) güncelleyebilirsin.
>
<img width="1917" height="525" alt="image" src="https://github.com/user-attachments/assets/0f2ffcc1-ca18-43b3-a95e-2d1b77fa9aa0" />


## Çalıştırma

Tüm dosyaları aynı klasörde tutarak terminale şu komutlardan birini yazabilirsin:

* **Masaüstü arayüzünü açmak için:**
  ```bash
  python arayuz.py
