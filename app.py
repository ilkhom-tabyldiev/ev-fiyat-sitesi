import os

import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Notebook'ta kaydettiğimiz dosyayı aç
kayit = joblib.load("model.joblib")
model = kayit["model"]
ilceler = kayit["ilceler"]

# Ekranda Türkçe karakterli göstermek için (kadikoy -> Kadıköy)
GUZEL_AD = {
    "arnavutkoy": "Arnavutköy", "atasehir": "Ataşehir", "avcilar": "Avcılar",
    "bagcilar": "Bağcılar", "bahcelievler": "Bahçelievler", "bakirkoy": "Bakırköy",
    "basaksehir": "Başakşehir", "bayrampasa": "Bayrampaşa", "besiktas": "Beşiktaş",
    "beylikduzu": "Beylikdüzü", "beyoglu": "Beyoğlu", "buyukcekmece": "Büyükçekmece",
    "catalca": "Çatalca", "cekmekoy": "Çekmeköy", "eyupsultan": "Eyüpsultan",
    "gaziosmanpasa": "Gaziosmanpaşa", "gungoren": "Güngören", "kadikoy": "Kadıköy",
    "kagithane": "Kağıthane", "kucukcekmece": "Küçükçekmece", "sariyer": "Sarıyer",
    "sile": "Şile", "sisli": "Şişli", "umraniye": "Ümraniye", "uskudar": "Üsküdar",
}
secenekler = {ilce: GUZEL_AD.get(ilce, ilce.capitalize()) for ilce in ilceler}


def fiyat_tahmin(m2, ilce):
    ev = pd.DataFrame({"log_m2": [np.log(m2)], "ilce": [ilce]})
    return round(np.exp(model.predict(ev)[0]))


@app.route("/", methods=["GET", "POST"])
def anasayfa():
    sonuc = hata = None
    m2 = request.form.get("m2", "")
    ilce = request.form.get("ilce", "")

    if request.method == "POST":
        try:
            sayi = float(m2.replace(",", "."))
        except ValueError:
            sayi = 0

        if not 30 <= sayi <= 400:
            hata = "Metrekare 30 ile 400 arasında bir sayı olmalı."
        elif ilce not in secenekler:
            hata = "Lütfen bir ilçe seç."
        else:
            sonuc = f"{fiyat_tahmin(sayi, ilce):,}".replace(",", ".")

    return render_template("index.html", secenekler=secenekler, m2=m2,
                           ilce=ilce, sonuc=sonuc, hata=hata)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
