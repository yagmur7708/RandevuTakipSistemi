
import numpy as np
import pandas as pd


def ortalama_ucret_hesapla(randevular):
    tamamlanan = [
        r.ucret for r in randevular
        if r.durum == "Tamamlandı"
    ]

    if not tamamlanan:
        print("Henüz tamamlanmış randevu bulunmuyor.")
        return

    ortalama = np.mean(tamamlanan)

    print(f"\nOrtalama hizmet ücreti: {ortalama:.2f} TL")


def gelir_kar_raporu(randevular):
    tamamlanan = [
        r for r in randevular
        if r.durum == "Tamamlandı"
    ]

    if not tamamlanan:
        print("\nHenüz tamamlanmış hizmet yok.")
        return

    veriler = []

    for r in tamamlanan:
        veriler.append({
            "Hizmet": r.hizmet,
            "Gelir": r.ucret,
            "Maliyet": r.maliyet,
            "Kar": r.ucret - r.maliyet
        })

    df = pd.DataFrame(veriler)

    rapor = df.groupby("Hizmet").agg(
        Tamamlanan_Randevu=("Hizmet", "count"),
        Toplam_Gelir=("Gelir", "sum"),
        Toplam_Maliyet=("Maliyet", "sum"),
        Toplam_Kar=("Kar", "sum")
    )

    toplam_gelir = df["Gelir"].sum()
    toplam_maliyet = df["Maliyet"].sum()
    toplam_kar = toplam_gelir - toplam_maliyet

    kar_yuzdesi = (
        (toplam_kar / toplam_gelir) * 100
        if toplam_gelir > 0 else 0
    )

    print("\n========== HİZMET RAPORU ==========")
    print(rapor.to_string())

    print("\n========== GENEL RAPOR ==========")
    print(f"Toplam Gelir: {toplam_gelir:.2f} TL")
    print(f"Toplam Maliyet: {toplam_maliyet:.2f} TL")
    print(f"Toplam Kar: {toplam_kar:.2f} TL")
    print(f"Kar Oranı: %{kar_yuzdesi:.2f}")
