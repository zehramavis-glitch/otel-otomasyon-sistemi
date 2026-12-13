from odalar import (
    GECERLI_ODA_TIPLERI,
    ODATIPI_DELUXE,
    ODATIPI_STANDART_CIFT,
    ODATIPI_STANDART_TEK,
    ODATIPI_SUIT,
    Oda,
    oda_ekle,
    oda_raporu_yazdir,
    oda_ucretini_degistir,
    odalari_listele,
)
import rezervasyon

RESET = "\033[0m"
KALIN = "\033[1m"
KIRMIZI = "\033[31m"
YESIL = "\033[32m"
SARI = "\033[33m"
MAVI = "\033[34m"


def renklendir(metin, renk="", stil=""):
    return f"{stil}{renk}{metin}{RESET}"


def baslangic_odalari():
    return [
        Oda("101", ODATIPI_STANDART_TEK, 1500.0),
        Oda("102", ODATIPI_STANDART_CIFT, 2200.0),
        Oda("103", ODATIPI_STANDART_TEK, 1500.0),
        Oda("104", ODATIPI_STANDART_CIFT, 2200.0),
        Oda("201", ODATIPI_DELUXE, 3200.0),
        Oda("202", ODATIPI_DELUXE, 3200.0),
        Oda("301", ODATIPI_SUIT, 4500.0),
    ]


def main():
    odalar = baslangic_odalari()
    rezervasyonlar = {}

    while True:
        print(renklendir("\n=== OTEL OTOMASYON SISTEMI ===", MAVI, KALIN))
        print("1. Odalari Listele")
        print("2. Bos Odalari Listele")
        print("3. Yeni Oda Ekle")
        print("4. Oda Ucreti Guncelle")
        print("5. Check-in Yap")
        print("6. Check-out Yap")
        print("7. Rezervasyon Iptal Et")
        print("8. Konaklama Suresi Uzat")
        print("9. Rezervasyonlari Listele")
        print("10. Musteri Ara")
        print("11. Oda Durum Ozeti")
        print("12. Gunluk Rapor ve Ciro")
        print("0. Cikis")

        secim = input("Seciminiz: ").strip()

        if secim == "1":
            odalari_listele(odalar)
        elif secim == "2":
            odalari_listele(odalar, sadece_bos=True)
        elif secim == "3":
            no = input("Oda No: ")
            for i, tip in enumerate(GECERLI_ODA_TIPLERI, 1):
                print(f"{i}. {tip}")
            try:
                tip_idx = int(input("Oda Tipi No: ")) - 1
                ucret = float(input("Gecelik Ucret: "))
                if 0 <= tip_idx < len(GECERLI_ODA_TIPLERI) and oda_ekle(
                    odalar, no, GECERLI_ODA_TIPLERI[tip_idx], ucret
                ):
                    print(renklendir("Oda eklendi.", YESIL))
                else:
                    print(renklendir("Oda eklenemedi.", KIRMIZI))
            except ValueError:
                print(renklendir("Gecersiz sayi girisi.", KIRMIZI))
        elif secim == "4":
            no = input("Oda No: ")
            try:
                ucret = float(input("Yeni Ucret: "))
                if oda_ucretini_degistir(odalar, no, ucret):
                    print(renklendir("Ucret guncellendi.", YESIL))
                else:
                    print(renklendir("Ucret guncellenemedi.", KIRMIZI))
            except ValueError:
                print(renklendir("Gecersiz sayi girisi.", KIRMIZI))
        elif secim == "5":
            ad = input("Musteri Adi: ")
            no = input("Oda No: ")
            try:
                gece = int(input("Gece Sayisi: "))
                if rezervasyon.check_in_yap(odalar, rezervasyonlar, ad, no, gece):
                    print(renklendir("Check-in tamamlandi.", YESIL))
                else:
                    print(renklendir("Check-in yapilamadi.", KIRMIZI))
            except ValueError:
                print(renklendir("Gecersiz sayi girisi.", KIRMIZI))
        elif secim == "6":
            no = input("Oda No: ")
            if rezervasyon.check_out_yap(odalar, rezervasyonlar, no):
                print(renklendir("Check-out tamamlandi.", YESIL))
            else:
                print(renklendir("Check-out yapilamadi.", KIRMIZI))
        elif secim == "7":
            try:
                rez_no = int(input("Rezervasyon No: "))
                if rezervasyon.rezervasyon_iptal_et(odalar, rezervasyonlar, rez_no):
                    print(renklendir("Rezervasyon iptal edildi.", SARI))
                else:
                    print(renklendir("Iptal islemi basarisiz.", KIRMIZI))
            except ValueError:
                print(renklendir("Gecersiz sayi girisi.", KIRMIZI))
        elif secim == "8":
            no = input("Oda No: ")
            try:
                ek = int(input("Ek Gece Sayisi: "))
                if rezervasyon.konaklama_suresi_uzat(odalar, rezervasyonlar, no, ek):
                    print(renklendir("Sure uzatildi.", YESIL))
                else:
                    print(renklendir("Sure uzatilamadi.", KIRMIZI))
            except ValueError:
                print(renklendir("Gecersiz sayi girisi.", KIRMIZI))
        elif secim == "9":
            rezervasyon.rezervasyonlari_listele(rezervasyonlar)
        elif secim == "10":
            aranan = input("Aranacak Musteri Adi: ")
            rezervasyon.musteri_ile_rezervasyon_ara(rezervasyonlar, aranan)
        elif secim == "11":
            oda_raporu_yazdir(odalar)
        elif secim == "12":
            rezervasyon.gunluk_rapor_yazdir(odalar, rezervasyonlar)
        elif secim == "0":
            print("Programdan cikiliyor...")
            break
        else:
            print(renklendir("Gecersiz secim.", KIRMIZI))


if __name__ == "__main__":
    main()