
import json
from datetime import datetime

from randevu import Randevu
from rapor import ortalama_ucret_hesapla, gelir_kar_raporu


DOSYA_ADI = "randevular.json"

# Hizmetlerin ücretleri ve maliyetleri
HIZMETLER = {
    "Masaj": {"ucret": 800, "maliyet": 300},
    "Yoga": {"ucret": 400, "maliyet": 150},
    "Cilt Bakimi": {"ucret": 1000, "maliyet": 450},
    "Pilates": {"ucret": 600, "maliyet": 250},
    "Fizyoterapi": {"ucret": 1200, "maliyet": 600}
}


# JSON dosyasından randevuları yükler
def randevulari_yukle():
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)

        randevular = []

        for veri in veriler:
            randevu = Randevu.sozlukten_olustur(veri)
            randevular.append(randevu)

        return randevular

    except FileNotFoundError:
        return []

    except (json.JSONDecodeError, KeyError, TypeError) as hata:
        print("Kayıt dosyası okunamadı:", hata)
        return []


# Randevuları JSON dosyasına kaydeder
def randevulari_kaydet(randevular):
    veriler = []

    for randevu in randevular:
        veriler.append(randevu.sozluge_cevir())

    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            json.dump(veriler, dosya, ensure_ascii=False, indent=4)

    except OSError as hata:
        print("Dosya kaydedilemedi:", hata)


# İlk çalıştırmada 20 örnek randevu oluşturur
def ornek_verileri_ekle(randevular):

    if len(randevular) > 0:
        return randevular

    ornekler = [
        ("Ayşe Yılmaz", "2026-12-04", "09:00", "Masaj", "Tamamlandı"),
        ("Mehmet Demir", "2026-12-04", "10:00", "Yoga", "Tamamlandı"),
        ("Zeynep Kaya", "2026-12-04", "11:00", "Pilates", "Tamamlandı"),
        ("Ali Çelik", "2026-12-04", "12:00", "Cilt Bakimi", "Tamamlandı"),
        ("Elif Şahin", "2026-12-04", "13:00", "Fizyoterapi", "Tamamlandı"),

        ("Can Yıldız", "2026-12-05", "09:00", "Masaj", "Tamamlandı"),
        ("Ece Aydın", "2026-12-05", "10:00", "Yoga", "Tamamlandı"),
        ("Mert Koç", "2026-12-05", "11:00", "Pilates", "Tamamlandı"),
        ("Selin Arslan", "2026-12-05", "12:00", "Cilt Bakimi", "Tamamlandı"),
        ("Emre Doğan", "2026-12-05", "13:00", "Fizyoterapi", "Tamamlandı"),

        ("Deniz Kurt", "2026-12-06", "09:00", "Masaj", "Aktif"),
        ("Buse Öz", "2026-12-06", "10:00", "Yoga", "Aktif"),
        ("Kerem Polat", "2026-12-06", "11:00", "Pilates", "Aktif"),
        ("Duru Akın", "2026-12-06", "12:00", "Cilt Bakimi", "Aktif"),
        ("Eren Aslan", "2026-12-06", "13:00", "Fizyoterapi", "Aktif"),

        ("Melis Güneş", "2026-12-07", "09:00", "Masaj", "İptal"),
        ("Burak Şen", "2026-12-07", "10:00", "Yoga", "İptal"),
        ("Naz Yalçın", "2026-12-07", "11:00", "Pilates", "Aktif"),
        ("Arda Eren", "2026-12-07", "12:00", "Cilt Bakimi", "Aktif"),
        ("İrem Taş", "2026-12-07", "13:00", "Fizyoterapi", "Aktif")
    ]

    for i, bilgi in enumerate(ornekler, 1):

        ad = bilgi[0]
        tarih = bilgi[1]
        saat = bilgi[2]
        hizmet = bilgi[3]
        durum = bilgi[4]

        ucret = HIZMETLER[hizmet]["ucret"]
        maliyet = HIZMETLER[hizmet]["maliyet"]

        yeni_randevu = Randevu(
            i, ad, tarih, saat,
            hizmet, ucret, maliyet, durum
        )

        randevular.append(yeni_randevu)

    randevulari_kaydet(randevular)

    print("20 örnek randevu oluşturuldu.")

    return randevular


# Bir saatlik randevu çakışmasını kontrol eder
def saat_dolu_mu(randevular, tarih, saat):

    yeni_saat = datetime.strptime(saat, "%H:%M")
    yeni_dakika = yeni_saat.hour * 60 + yeni_saat.minute

    for randevu in randevular:

        if randevu.tarih == tarih and randevu.durum == "Aktif":

            eski_saat = datetime.strptime(randevu.saat, "%H:%M")
            eski_dakika = eski_saat.hour * 60 + eski_saat.minute

            if abs(yeni_dakika - eski_dakika) < 60:
                return True

    return False


# Yeni randevu ekler
def randevu_ekle(randevular):

    print("\n--- YENİ RANDEVU EKLE ---")

    ad = input("Müşteri adı: ").strip()

    if not ad:
        print("HATA: Müşteri adı boş bırakılamaz!")
        return

    tarih = input("Tarih (YYYY-AA-GG): ").strip()

    try:
        datetime.strptime(tarih, "%Y-%m-%d")

    except ValueError:
        print("HATA: Geçersiz tarih!")
        print("Örnek: 2026-12-10")
        return

    saat = input("Saat (SS:DD): ").strip()

    try:
        datetime.strptime(saat, "%H:%M")

    except ValueError:
        print("HATA: Geçersiz saat!")
        print("Örnek: 14:00")
        return

    print("\n--- HİZMETLER ---")

    hizmet_listesi = list(HIZMETLER.keys())

    for i, hizmet in enumerate(hizmet_listesi, 1):

        ucret = HIZMETLER[hizmet]["ucret"]

        print(f"{i}. {hizmet} - {ucret} TL")

    try:
        secim = int(input("Hizmet seçiniz: "))

        if secim < 1 or secim > len(hizmet_listesi):
            print("Geçersiz hizmet seçimi!")
            return

    except ValueError:
        print("Lütfen sayı giriniz!")
        return

    hizmet = hizmet_listesi[secim - 1]

    if saat_dolu_mu(randevular, tarih, saat):
        print("Bu saatte başka bir randevu var!")
        return

    ucret = HIZMETLER[hizmet]["ucret"]
    maliyet = HIZMETLER[hizmet]["maliyet"]

    yeni_id = max(
        (r.randevu_id for r in randevular),
        default=0
    ) + 1

    yeni_randevu = Randevu(
        yeni_id,
        ad,
        tarih,
        saat,
        hizmet,
        ucret,
        maliyet
    )

    randevular.append(yeni_randevu)

    randevulari_kaydet(randevular)

    print("Randevu başarıyla eklendi!")


# Bütün randevuları listeler
def randevulari_listele(randevular):

    print("\n--- TÜM RANDEVULAR ---")

    if len(randevular) == 0:
        print("Kayıtlı randevu bulunmuyor.")
        return

    for randevu in randevular:
        print(randevu.bilgileri_goster())


# Müşteri adına göre arama yapar
def randevu_ara(randevular):

    aranan = input("Müşteri adı: ").strip().casefold()

    if not aranan:
        print("Arama alanı boş bırakılamaz!")
        return

    bulundu = False

    for randevu in randevular:

        if aranan in randevu.ad.casefold():

            print(randevu.bilgileri_goster())
            bulundu = True

    if not bulundu:
        print("Randevu bulunamadı.")


# Randevuyu iptal eder
def randevu_iptal_et(randevular):

    try:
        randevu_id = int(input("İptal edilecek randevu ID: "))

    except ValueError:
        print("Lütfen geçerli bir ID giriniz!")
        return

    for randevu in randevular:

        if randevu.randevu_id == randevu_id:

            if randevu.durum != "Aktif":
                print("Bu randevu aktif değil!")
                return

            randevu.durum = "İptal"

            randevulari_kaydet(randevular)

            print("Randevu iptal edildi!")
            return

    print("Randevu bulunamadı.")


# Randevuyu tamamlandı olarak işaretler
def randevu_tamamla(randevular):

    try:
        randevu_id = int(input("Tamamlanacak randevu ID: "))

    except ValueError:
        print("Lütfen geçerli bir ID giriniz!")
        return

    for randevu in randevular:

        if randevu.randevu_id == randevu_id:

            if randevu.durum != "Aktif":
                print("Bu randevu aktif değil!")
                return

            randevu.durum = "Tamamlandı"

            randevulari_kaydet(randevular)

            print("Randevu tamamlandı!")
            return

    print("Randevu bulunamadı.")


# Ana menü
def menu():

    randevular = randevulari_yukle()

    randevular = ornek_verileri_ekle(randevular)

    while True:

        print("\n")
        print("=" * 40)
        print("       RANDEVU TAKİP SİSTEMİ")
        print("=" * 40)

        print("1. Randevu Ekle")
        print("2. Randevuları Listele")
        print("3. Randevu Ara")
        print("4. Randevu İptal Et")
        print("5. Randevu Tamamla")
        print("6. Gelir ve Kâr Raporu")
        print("7. Ortalama Hizmet Ücreti")
        print("0. Programdan Çık")

        print("=" * 40)

        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            randevu_ekle(randevular)

        elif secim == "2":
            randevulari_listele(randevular)

        elif secim == "3":
            randevu_ara(randevular)

        elif secim == "4":
            randevu_iptal_et(randevular)

        elif secim == "5":
            randevu_tamamla(randevular)

        elif secim == "6":
            gelir_kar_raporu(randevular)

        elif secim == "7":
            ortalama_ucret_hesapla(randevular)

        elif secim == "0":
            randevulari_kaydet(randevular)
            print("Program kapatılıyor. İyi günler!")
            break

        else:
            print("HATA: 0-7 arasında bir seçim yapınız!")


# Programı başlatır
if __name__ == "__main__":
    menu()
