"""
QR Tehlike Analizi - URL Güvenlik Analiz Servisi
Siber Güvenlik Dersi Projesi

Kullanım:
  pip install flask flask-cors requests
  python app.py
  
Servis: http://localhost:5000
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from analyzer import URLAnalyzer

app = Flask(__name__)
CORS(app)  # Arkadaşının arayüzünün farklı port'tan erişebilmesi için

analyzer = URLAnalyzer()


@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "servis": "QR Tehlike Analizi",
        "versiyon": "1.0",
        "endpoint": "POST /analyze",
        "ornek": {
            "url": "http://verify-account-example.com"
        }
    })


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Gelen URL'yi analiz eder, risk puanı ve kontrol sonuçlarını döner.
    
    Beklenen JSON gövde:
        { "url": "http://ornek.com" }
    
    Dönen JSON:
        {
          "url": "...",
          "risk_score": 0-100,
          "risk_level": "Güvenli / Düşük Risk / Orta Risk / Yüksek Risk / Tehlikeli",
          "checks": [ { "name": ..., "status": ..., "message": ..., "score": ... } ]
        }
    """
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"hata": "JSON gövdesinde 'url' alanı gerekli."}), 400

    url = data["url"].strip()

    if not url:
        return jsonify({"hata": "URL boş olamaz."}), 400

    sonuc = analyzer.analiz_et(url)
    return jsonify(sonuc)


@app.route("/test", methods=["GET"])
def test_ornekler():
    """
    Birkaç farklı URL'yi otomatik test eder.
    Geliştirme sırasında kontrol için kullanılabilir.
    """
    test_url_listesi = [
        "https://www.google.com",
        "http://verify-account-example.com",
        "http://192.168.1.1/login",
        "https://bit.ly/3xAbc12",
        "http://paypal-security-update.free.fr/verify?user=admin&token=abc123",
    ]

    sonuclar = []
    for url in test_url_listesi:
        sonuc = analyzer.analiz_et(url)
        sonuclar.append({
            "url": url,
            "risk_score": sonuc["risk_score"],
            "risk_level": sonuc["risk_level"]
        })

    return jsonify(sonuclar)


if __name__ == "__main__":
    print("=" * 50)
    print("  QR Tehlike Analizi Servisi Başlatılıyor...")
    print("  Adres: http://localhost:5000")
    print("  Test:  http://localhost:5000/test")
    print("=" * 50)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
