from odalar import oda_ara, oda_raporu_yazdir

INDIRIM_ESIK_GECE = 5
INDIRIM_ORANI = 0.10


class Rezervasyon:
    def __init__(
        self, rez_no, musteri_adi, oda_no, gece_sayisi, toplam_tutar, giris_gecelik_ucret=None
    ):
        self.rez_no = rez_no
        self.musteri_adi = musteri_adi
        self.oda_no = oda_no
        self.gece_sayisi = gece_sayisi
        self.toplam_tutar = toplam_tutar
        self.giris_gecelik_ucret = giris_gecelik_ucret
        self.durum = "Aktif"

    def gece_uzat(self, ek_gece, gecelik_ucret):
        if self.durum != "Aktif" or ek_gece <= 0:
            return False
        baz_ucret = (
            self.giris_gecelik_ucret
            if self.giris_gecelik_ucret is not None
            else gecelik_ucret
        )
        self.gece_sayisi += ek_gece
        _, _, yeni_net = ucret_hesapla(baz_ucret, self.gece_sayisi)
        self.toplam_tutar = yeni_net
        return True

    def ozet_yazdir(self):
        print(
            f"Rez #{self.rez_no} | Musteri: {self.musteri_adi} | "
            f"Oda: {self.oda_no} | Gece: {self.gece_sayisi} | "
            f"Tutar: {self.toplam_tutar:.2f} TL | Durum: {self.durum}"
        )


def ucret_hesapla(gecelik_ucret, gece_sayisi):
    ara_toplam = gecelik_ucret * gece_sayisi
    indirim_tutari = ara_toplam * INDIRIM_ORANI if gece_sayisi >= INDIRIM_ESIK_GECE else 0.0
    net_tutar = round(ara_toplam - indirim_tutari, 2)
    return round(ara_toplam, 2), round(indirim_tutari, 2), net_tutar


def check_in_yap(oda_listesi, rezervasyon_sozlugu, musteri_adi, oda_no, gece_sayisi):
    temiz_ad = musteri_adi.strip()
    if len(temiz_ad) < 2 or gece_sayisi <= 0:
        return False

    oda = oda_ara(oda_listesi, oda_no)
    if oda is None or oda.dolu_mu:
        return False

    _, _, net_tutar = ucret_hesapla(oda.gecelik_ucret, gece_sayisi)
    yeni_no = max(rezervasyon_sozlugu.keys(), default=0) + 1
    rezervasyon_sozlugu[yeni_no] = Rezervasyon(
        yeni_no,
        temiz_ad,
        oda.oda_no,
        gece_sayisi,
        net_tutar,
        giris_gecelik_ucret=oda.gecelik_ucret,
    )
    oda.dolu_mu = True
    return True


def oda_aktif_rezervasyonunu_bul(rezervasyon_sozlugu, oda_no):
    hedef_no = oda_no.strip().upper()
    for rez in rezervasyon_sozlugu.values():
        if rez.oda_no.upper() == hedef_no and rez.durum == "Aktif":
            return rez
    return None


def check_out_yap(oda_listesi, rezervasyon_sozlugu, oda_no):
    oda = oda_ara(oda_listesi, oda_no)
    if oda is None or not oda.dolu_mu:
        return False

    aktif_rez = oda_aktif_rezervasyonunu_bul(rezervasyon_sozlugu, oda.oda_no)
    if aktif_rez is not None:
        aktif_rez.durum = "Cikis Yapildi"
    oda.dolu_mu = False
    return True


def rezervasyon_iptal_et(oda_listesi, rezervasyon_sozlugu, rez_no):
    rez = rezervasyon_sozlugu.get(rez_no)
    if rez is None or rez.durum != "Aktif":
        return False

    rez.durum = "Iptal Edildi"
    oda = oda_ara(oda_listesi, rez.oda_no)
    if oda is not None:
        oda.dolu_mu = False
    return True


def konaklama_suresi_uzat(oda_listesi, rezervasyon_sozlugu, oda_no, ek_gece):
    oda = oda_ara(oda_listesi, oda_no)
    if oda is None:
        return False
    aktif_rez = oda_aktif_rezervasyonunu_bul(rezervasyon_sozlugu, oda.oda_no)
    if aktif_rez is None:
        return False
    return aktif_rez.gece_uzat(ek_gece, oda.gecelik_ucret)


def rezervasyonlari_listele(rezervasyon_sozlugu, sadece_aktif=False):
    for rez in rezervasyon_sozlugu.values():
        if sadece_aktif and rez.durum != "Aktif":
            continue
        rez.ozet_yazdir()


def musteri_ile_rezervasyon_ara(rezervasyon_sozlugu, aranan_ad):
    hedef = aranan_ad.strip().lower()
    if not hedef:
        return
    for rez in rezervasyon_sozlugu.values():
        if hedef in rez.musteri_adi.lower():
            rez.ozet_yazdir()


def gelir_ozeti_hesapla(rezervasyon_sozlugu):
    toplam_ciro = 0.0
    aktif_sayisi = 0
    cikis_sayisi = 0
    iptal_sayisi = 0

    for rez in rezervasyon_sozlugu.values():
        if rez.durum == "Aktif":
            aktif_sayisi += 1
            toplam_ciro += rez.toplam_tutar
        elif rez.durum == "Cikis Yapildi":
            cikis_sayisi += 1
            toplam_ciro += rez.toplam_tutar
        elif rez.durum == "Iptal Edildi":
            iptal_sayisi += 1

    return round(toplam_ciro, 2), aktif_sayisi, cikis_sayisi, iptal_sayisi


def gunluk_rapor_yazdir(oda_listesi, rezervasyon_sozlugu):
    oda_raporu_yazdir(oda_listesi)
    toplam_ciro, aktif_sayisi, cikis_sayisi, iptal_sayisi = gelir_ozeti_hesapla(
        rezervasyon_sozlugu
    )
    print(
        f"Aktif: {aktif_sayisi} | Cikis: {cikis_sayisi} | "
        f"Iptal: {iptal_sayisi} | Ciro: {toplam_ciro:.2f} TL"
    )