# İstanbul Ev Fiyat Tahmini

Evin net alanı (m²) ve ilçesi girildiğinde tahmini fiyatını gösteren web sitesi. Bulut Bilişim dersi için hazırlandı.

**Canlı site:** https://ev-fiyat-sitesi.onrender.com/

## Nasıl çalışıyor?

1. Kullanıcı m² ve ilçe girer.
2. `app.py` bu bilgileri eğitilmiş modele verir.
3. Modelin tahmin ettiği fiyat sayfada gösterilir.

## Model

- **Veri:** İstanbul'daki yaklaşık 25 bin satılık ev ilanı (2021 sonu – Mart 2022). Hatalı ilanlar temizlendi.
- **Yöntem:** Doğrusal regresyon. Fiyat ve m² logaritmaya çevrildi, ilçe One-Hot Encoding ile sayıya dönüştürüldü.
- **Test:** Verinin %80'i eğitim, %20'si test için kullanıldı.
- **Sonuç:** Test verisinde tahminlerin yarısı %34'ten az yanılıyor. Sadece m² kullanıldığında bu değer yaklaşık %55'ti.

## Kullanılan teknolojiler

Python, scikit-learn, pandas, Flask, Docker, Render

## Bilgisayarda çalıştırma

```bash
docker build -t ev-fiyat .
docker run -p 5000:5000 ev-fiyat
```

Sonra tarayıcıda `http://localhost:5000` adresini aç.

## Sınırlar

- Fiyatlar 2022 başına aittir, bugünkü fiyatları göstermez.
- Veri ilan fiyatlarından oluşur, gerçek satış fiyatları değildir.
- Oda sayısı, bina yaşı ve kat gibi özellikler kullanılmadı.
- Sadece İstanbul'da 30–400 m² arası evler için çalışır.

## Veri kaynağı

[Zexa05/Istanbul_House_Price_Prediction](https://github.com/Zexa05/Istanbul_House_Price_Prediction)
