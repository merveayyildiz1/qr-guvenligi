"""
Analiz modülünü doğrudan test eder.
Flask'ı başlatmadan çalıştırabilirsiniz:

  python test_analyzer.py
"""

from analyzer import URLAnalyzer

analyzer = URLAnalyzer()

test_url_listesi = [


    # Güvenli
    "https://www.google.com",

    # HTTP kullanan normal site
    "http://musteridestegi.firmaniz.com",

    # Şüpheli kelimeler
    "http://verify-account-example.com",

    # IP adresi kullanımı
    "http://192.168.1.1/admin/login",

    # URL kısaltıcı
    "https://bit.ly/3xAbc12",

    # Birden fazla risk faktörü
    "http://paypal-security-update-confirm.free.fr/account/verify?user=admin&token=abc123&session=xyz789",

    # @ karakteri kullanımı
    "http://www.gercek.com@sahte-site.com/giris",

    # Çok fazla alt alan adı
    "http://login.verify.account.secure.bank.example.com",

    # Çok fazla tire
    "https://paypal-security-update-account-confirm-login.com",

    # DNS hatalı domain
    "http://bu-domain-muhtemelen-yok-123456789.com",

    # Yeni açılmış olabilecek domain
    "https://example.xyz",

    # Kara liste testi
    "http://malicious-site.com"

]

RENKLER = {
    "safe":    "\033[92m✓\033[0m",   # yeşil
    "warning": "\033[93m⚠\033[0m",   # sarı
    "risk":    "\033[91m✗\033[0m",   # kırmızı
}

SEVIYE_RENK = {
    "Güvenli":     "\033[92m",
    "Düşük Risk":  "\033[96m",
    "Orta Risk":   "\033[93m",
    "Yüksek Risk": "\033[91m",
    "Tehlikeli":   "\033[91m\033[1m",
}
RESET = "\033[0m"

print("\n" + "=" * 60)
print("  QR Tehlike Analizi — Test Sonuçları")
print("=" * 60)

for url in test_url_listesi:
    sonuc = analyzer.analiz_et(url)
    seviye = sonuc["risk_level"]
    puan = sonuc["risk_score"]
    renk = SEVIYE_RENK.get(seviye, "")

    print(f"\n{'─' * 60}")
    print(f"URL   : {url[:70]}{'...' if len(url) > 70 else ''}")
    print(f"Sonuç : {renk}{seviye} (Puan: {puan}/100){RESET}")
    print("Kontroller:")
    for k in sonuc["checks"]:
        isaret = RENKLER.get(k["status"], "?")
        print(f"  {isaret} [{k['score']:2d}p] {k['name']}: {k['message']}")

print("\n" + "=" * 60)
print("  Test tamamlandı.")
print("=" * 60 + "\n")
