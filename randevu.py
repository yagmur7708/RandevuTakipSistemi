
class Musteri:
    def __init__(self, ad):
        self.ad = ad


class Randevu(Musteri):
    def __init__(self, randevu_id, ad, tarih, saat,
                 hizmet, ucret, maliyet,
                 durum="Aktif"):

        super().__init__(ad)

        self.randevu_id = randevu_id
        self.tarih = tarih
        self.saat = saat
        self.hizmet = hizmet
        self.ucret = ucret
        self.maliyet = maliyet
        self.durum = durum

    def bilgileri_goster(self):
        return (
            f"ID: {self.randevu_id} | "
            f"Müşteri: {self.ad} | "
            f"Tarih: {self.tarih} | "
            f"Saat: {self.saat} | "
            f"Hizmet: {self.hizmet} | "
            f"Ücret: {self.ucret} TL | "
            f"Durum: {self.durum}"
        )

    def sozluge_cevir(self):
        return {
            "randevu_id": self.randevu_id,
            "ad": self.ad,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet": self.hizmet,
            "ucret": self.ucret,
            "maliyet": self.maliyet,
            "durum": self.durum
        }

    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            veri["randevu_id"],
            veri["ad"],
            veri["tarih"],
            veri["saat"],
            veri["hizmet"],
            veri["ucret"],
            veri["maliyet"],
            veri["durum"]
        )
