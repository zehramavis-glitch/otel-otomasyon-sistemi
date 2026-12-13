ODATIPI_STANDART_TEK = "Standart Tek Kisilik"
ODATIPI_STANDART_CIFT = "Standart Cift Kisilik"
ODATIPI_DELUXE = "Deluxe"
ODATIPI_SUIT = "Suit"

GECERLI_ODA_TIPLERI = [
    ODATIPI_STANDART_TEK,
    ODATIPI_STANDART_CIFT,
    ODATIPI_DELUXE,
    ODATIPI_SUIT,
]


class Oda:
    def __init__(self, oda_no, oda_tipi, gecelik_ucret, dolu_mu=False):
        self.oda_no = oda_no
        self.oda_tipi = oda_tipi
        self.gecelik_ucret = gecelik_ucret
        self.dolu_mu = dolu_mu

    def durum_metni(self):
        return "Dolu" if self.dolu_mu else "Bos"

    def ucret_guncelle(self, yeni_ucret):
        if yeni_ucret <= 0:
            return False
        self.gecelik_ucret = yeni_ucret
        return True

    def bilgi_yazdir(self):
        print(
            f"Oda {self.oda_no} | Tip: {self.oda_tipi} | "
            f"Ucret: {self.gecelik_ucret:.2f} TL | Durum: {self.durum_metni()}"
        )


def oda_ara(oda_listesi, aranan_no):
    temiz_no = aranan_no.strip().upper()
    for oda in oda_listesi:
        if oda.oda_no.upper() == temiz_no:
            return oda
    return None


def oda_no_gecerli_mi(oda_no):
    temiz = oda_no.strip()
    return len(temiz) > 0 and temiz.isalnum()


def oda_ekle(oda_listesi, oda_no, oda_tipi, gecelik_ucret):
    temiz_no = oda_no.strip().upper()
    if not oda_no_gecerli_mi(temiz_no):
        return False
    if oda_tipi not in GECERLI_ODA_TIPLERI:
        return False
    if oda_ara(oda_listesi, temiz_no) is not None:
        return False
    if gecelik_ucret <= 0:
        return False

    oda_listesi.append(Oda(temiz_no, oda_tipi, gecelik_ucret, dolu_mu=False))
    return True


def oda_ucretini_degistir(oda_listesi, oda_no, yeni_ucret):
    oda = oda_ara(oda_listesi, oda_no)
    if oda is None:
        return False
    return oda.ucret_guncelle(yeni_ucret)


def odalari_listele(oda_listesi, sadece_bos=False, filtre_tip=None):
    for oda in oda_listesi:
        if sadece_bos and oda.dolu_mu:
            continue
        if filtre_tip is not None and oda.oda_tipi.lower() != filtre_tip.lower():
            continue
        oda.bilgi_yazdir()


def bos_ve_dolu_kume_ozeti(oda_listesi):
    bos_odalar = {oda.oda_no for oda in oda_listesi if not oda.dolu_mu}
    dolu_odalar = {oda.oda_no for oda in oda_listesi if oda.dolu_mu}
    return bos_odalar, dolu_odalar


def doluluk_yuzdesi_hesapla(oda_listesi):
    if not oda_listesi:
        return 0.0
    _, dolu_odalar = bos_ve_dolu_kume_ozeti(oda_listesi)
    return round((len(dolu_odalar) / len(oda_listesi)) * 100, 1)


def oda_raporu_yazdir(oda_listesi):
    bos_odalar, dolu_odalar = bos_ve_dolu_kume_ozeti(oda_listesi)
    oran = doluluk_yuzdesi_hesapla(oda_listesi)
    print(
        f"Toplam: {len(oda_listesi)} | Bos: {len(bos_odalar)} | "
        f"Dolu: {len(dolu_odalar)} | Doluluk: %{oran}"
    )