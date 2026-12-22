# Python yüklü hazır bir bilgisayar al
FROM python:3.13-slim

# Çalışma klasörü
WORKDIR /app

# Gerekli kütüphaneleri kur
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kendi dosyalarımızı kopyala
COPY . .

# Siteyi başlat (Render portu PORT değişkeniyle verir)
CMD gunicorn --bind 0.0.0.0:${PORT:-5000} app:app
