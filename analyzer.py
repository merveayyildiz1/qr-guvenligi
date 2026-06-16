import re
import socket


from urllib.parse import urlparse


URL_KISALTICILAR = {
    "bit.ly", "tinyurl.com", "goo.gl", "t.co", "ow.ly",
    "is.gd", "buff.ly", "adf.ly", "tiny.cc", "rb.gy",
    "cutt.ly", "shorturl.at", "clck.ru", "yourls.org"
}

SUPHECLI_KELIMELER = [
    "verify", "account", "secure", "login", "update", "confirm",
    "banking", "password", "credential", "paypal", "ebay", "amazon",
    "apple", "microsoft", "support", "alert", "suspend", "urgent",
    "free", "winner", "prize", "click", "limited", "offer",
    "dogrula", "hesap", "guvenlik", "odeme", "ucretsiz"
]

SUPHECLI_KARAKTERLER = ["@", ".."]

MAX_TIRE_SAYISI = 3


class URLAnalyzer:

    def analiz_et(self, url: str) -> dict:

        parsed = self._parse_url(url)

        gecerli, mesaj = self._url_gecerli_mi(url, parsed)

        if not gecerli:
            return {
                "url": url,
                "risk_score": 100,
                "risk_level": "Geçersiz URL",
                "checks": [{
                    "name": "URL Geçerlilik",
                    "status": "risk",
                    "message": mesaj,
                    "score": 100
                }]
            }

        kontroller = [
            self._kontrol_https(parsed),
            self._kontrol_ip_adresi(parsed),
            self._kontrol_url_uzunlugu(url),
            self._kontrol_url_kisaltici(parsed),
            self._kontrol_suphecli_kelimeler(url),
            self._kontrol_ozel_karakterler(url),
            self._kontrol_alt_alan_adlari(parsed),
            self._kontrol_tire_sayisi(parsed),
            self._kontrol_dns(parsed),
            self._kontrol_blacklist(parsed),
    
        ]

        toplam_puan = sum(k["score"] for k in kontroller)
        toplam_puan = min(toplam_puan, 100)

        return {
            "url": url,
            "risk_score": toplam_puan,
            "risk_level": self._risk_seviyesi(toplam_puan),
            "checks": kontroller
        }

    def _parse_url(self, url):

        if not url.startswith(("http://", "https://")):
            url = "http://" + url

        return urlparse(url)

    def _url_gecerli_mi(self, url, parsed):

        if not parsed.netloc:
            return False, "Geçerli alan adı bulunamadı."

        if len(url) < 8:
            return False, "URL çok kısa."

        return True, "Geçerli URL."

    def _kontrol_https(self, parsed):

        if parsed.scheme == "https":
            return {
                "name": "HTTPS Kontrolü",
                "status": "safe",
                "message": "HTTPS kullanılıyor.",
                "score": 0
            }

        return {
            "name": "HTTPS Kontrolü",
            "status": "risk",
            "message": "HTTPS kullanılmıyor.",
            "score": 20
        }

    def _kontrol_ip_adresi(self, parsed):

        host = parsed.hostname or ""

        ipv4_pattern = re.compile(
            r"^(\d{1,3}\.){3}\d{1,3}$"
        )

        if ipv4_pattern.match(host):
            return {
                "name": "IP Adresi Kontrolü",
                "status": "risk",
                "message": "Alan adı yerine IP adresi kullanılmış.",
                "score": 25
            }

        return {
            "name": "IP Adresi Kontrolü",
            "status": "safe",
            "message": "IP adresi kullanılmıyor.",
            "score": 0
        }

    def _kontrol_url_uzunlugu(self, url):

        uzunluk = len(url)

        if uzunluk > 200:
            return {
                "name": "URL Uzunluğu",
                "status": "risk",
                "message": f"URL çok uzun ({uzunluk}).",
                "score": 15
            }

        elif uzunluk > 100:
            return {
                "name": "URL Uzunluğu",
                "status": "warning",
                "message": f"URL uzun ({uzunluk}).",
                "score": 7
            }

        return {
            "name": "URL Uzunluğu",
            "status": "safe",
            "message": "URL uzunluğu normal.",
            "score": 0
        }

    def _kontrol_url_kisaltici(self, parsed):

        host = (parsed.hostname or "").lower().replace("www.", "")

        if host in URL_KISALTICILAR:
            return {
                "name": "URL Kısaltıcı",
                "status": "warning",
                "message": "URL kısaltıcı servis kullanılıyor.",
                "score": 15
            }

        return {
            "name": "URL Kısaltıcı",
            "status": "safe",
            "message": "URL kısaltıcı tespit edilmedi.",
            "score": 0
        }

    def _kontrol_suphecli_kelimeler(self, url):

        bulunanlar = [
            kelime
            for kelime in SUPHECLI_KELIMELER
            if kelime in url.lower()
        ]

        if len(bulunanlar) >= 3:
            return {
                "name": "Şüpheli Kelimeler",
                "status": "risk",
                "message": f"Şüpheli kelimeler bulundu: {', '.join(bulunanlar)}",
                "score": 25
            }

        elif bulunanlar:
            return {
                "name": "Şüpheli Kelimeler",
                "status": "warning",
                "message": f"Şüpheli kelime bulundu: {', '.join(bulunanlar)}",
                "score": 10
            }

        return {
            "name": "Şüpheli Kelimeler",
            "status": "safe",
            "message": "Şüpheli kelime bulunamadı.",
            "score": 0
        }

    def _kontrol_ozel_karakterler(self, url):

        if "@" in url:
            return {
                "name": "Özel Karakter Kontrolü",
                "status": "risk",
                "message": "@ karakteri bulundu.",
                "score": 20
            }

        if ".." in url:
            return {
                "name": "Özel Karakter Kontrolü",
                "status": "warning",
                "message": ".. karakteri bulundu.",
                "score": 10
            }

        return {
            "name": "Özel Karakter Kontrolü",
            "status": "safe",
            "message": "Şüpheli karakter bulunamadı.",
            "score": 0
        }

    def _kontrol_alt_alan_adlari(self, parsed):
        host = parsed.hostname or ""

        ipv4_pattern = re.compile(
            r"^(\d{1,3}\.){3}\d{1,3}$"
        )

        if ipv4_pattern.match(host):
            return {
        "name": "Alt Alan Adı",
        "status": "safe",
        "message": "IP adresi kullanıldığı için alt alan adı kontrolü uygulanmadı.",
        "score": 0
    }

        host = parsed.hostname or ""

        parcalar = host.split(".")

        subdomain_sayisi = max(0, len(parcalar) - 2)

        if subdomain_sayisi >= 3:
            return {
                "name": "Alt Alan Adı",
                "status": "risk",
                "message": "Fazla sayıda alt alan adı mevcut.",
                "score": 20
            }

        elif subdomain_sayisi == 2:
            return {
                "name": "Alt Alan Adı",
                "status": "warning",
                "message": "Birden fazla alt alan adı mevcut.",
                "score": 5
            }
        host = parsed.hostname or ""



        return {
            "name": "Alt Alan Adı",
            "status": "safe",
            "message": "Normal seviyede alt alan adı.",
            "score": 0
        }

    def _kontrol_tire_sayisi(self, parsed):

        host = parsed.hostname or ""

        tire_sayisi = host.count("-")

        if tire_sayisi > MAX_TIRE_SAYISI:
            return {
                "name": "Tire Sayısı",
                "status": "warning",
                "message": f"Alan adında {tire_sayisi} tire bulundu.",
                "score": 10
            }

        return {
            "name": "Tire Sayısı",
            "status": "safe",
            "message": "Tire sayısı normal.",
            "score": 0
        }

    def _kontrol_dns(self, parsed):

        try:

            socket.gethostbyname(parsed.hostname)

            return {
                "name": "DNS Kontrolü",
                "status": "safe",
                "message": "DNS kaydı bulundu.",
                "score": 0
            }

        except:
            return {
                "name": "DNS Kontrolü",
                "status": "warning",
                "message": "DNS kaydı bulunamadı.",
                "score": 15
            }

    def _kontrol_blacklist(self, parsed):

        try:

            with open("blacklist.txt", "r", encoding="utf-8") as f:
                blacklist = [x.strip() for x in f.readlines()]

            if parsed.hostname in blacklist:
                return {
                    "name": "Blacklist Kontrolü",
                    "status": "risk",
                    "message": "Alan adı kara listede.",
                    "score": 40
                }

        except:
            pass

        return {
            "name": "Blacklist Kontrolü",
            "status": "safe",
            "message": "Kara listede bulunamadı.",
            "score": 0
        }

    

    def _risk_seviyesi(self, puan):

        if puan == 0:
            return "Güvenli"

        elif puan <= 20:
            return "Düşük Risk"

        elif puan <= 45:
            return "Orta Risk"

        elif puan <= 70:
            return "Yüksek Risk"

        return "Tehlikeli"