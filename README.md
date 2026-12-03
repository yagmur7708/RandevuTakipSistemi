
# Python ile Randevu Takip Sistemi

## Projenin Amacı

Bu proje, bir sağlıklı yaşam kompleksi için hazırlanmış randevu ve gelir takip sistemidir.

Program Python dili kullanılarak geliştirilmiştir ve terminal üzerinden çalışmaktadır.

## Programın Özellikleri

- Yeni randevu ekleme
- Randevuları listeleme
- Müşteri adına göre randevu arama
- Randevu iptal etme
- Randevuyu tamamlandı olarak işaretleme
- Gelir ve kâr hesaplama
- Ortalama hizmet ücreti hesaplama
- Randevuları JSON dosyasına kaydetme
- Aynı gün ve saatte randevu çakışmasını önleme

## Kullanılan Teknolojiler

- Python
- JSON
- NumPy
- Pandas
- Nesne Yönelimli Programlama (OOP)
- Kalıtım
- Fonksiyonlar

## Dosyaların Açıklaması

- `main.py`: Programın ana menüsünü ve işlemlerini içerir.
- `randevu.py`: Müşteri ve randevu sınıflarını içerir.
- `rapor.py`: Gelir, kâr ve ortalama ücret hesaplamalarını içerir.
- `randevular.json`: Randevu kayıtlarını saklar.

## Hizmetler

Programda beş farklı hizmet bulunmaktadır:

| Hizmet | Ücret |
|---|---:|
| Masaj | 800 TL |
| Yoga | 400 TL |
| Cilt Bakımı | 1000 TL |
| Pilates | 600 TL |
| Fizyoterapi | 1200 TL |

## Kurulum

Öncelikle bilgisayarda Python kurulu olmalıdır.

Gerekli kütüphaneleri yüklemek için terminale şu komut yazılır:

```bash
python -m pip install numpy pandas
```

## Programı Çalıştırma

Proje klasörü terminalde açılır ve şu komut çalıştırılır:

```bash
python main.py
```

## Randevu Kayıt Sistemi

Randevular JSON dosyasında saklanmaktadır.

Program tekrar çalıştırıldığında daha önce kaydedilmiş randevular yeniden yüklenir.

## Raporlama

NumPy kütüphanesi ile tamamlanan hizmetlerin ortalama ücreti hesaplanır.

Pandas kütüphanesi ile hizmet türlerine göre tamamlanan randevu sayısı, toplam gelir, maliyet ve kâr raporlanır.

## Örnek Kayıtlar

Program ilk kez çalıştırıldığında 20 örnek randevu oluşturur.

## Ders Bilgisi

Ders: İleri Yazılım Teknikleri

Ödev: Python ile Randevu Takip Sistemi

## Geliştirici

Bu proje, İleri Yazılım Teknikleri dersi kapsamında bireysel ödev olarak hazırlanmıştır.
