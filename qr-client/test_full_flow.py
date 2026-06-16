from PIL import Image

from analyzer_client import AnalyzerServiceError, analyze_url
from qr_reader import QRCodeReadError, read_qr_code


def main() -> None:
    try:
        image = Image.open("sample_qr.png")

        url = read_qr_code(image)
        result = analyze_url(url)

        print("QR içinden çıkarılan URL:")
        print(url)

        print("\nAnaliz sonucu:")
        print("Risk puanı:", result["risk_score"])
        print("Risk seviyesi:", result["risk_level"])

        print("\nKontroller:")
        for check in result["checks"]:
            print(
                f"- {check['name']}: "
                f"{check['message']} "
                f"({check['score']} puan)"
            )

    except FileNotFoundError:
        print("sample_qr.png bulunamadı.")

    except QRCodeReadError as error:
        print(f"QR okuma hatası: {error}")

    except AnalyzerServiceError as error:
        print(f"Analiz servisi hatası: {error}")

    except Exception as error:
        print(f"Beklenmeyen hata: {error}")


if __name__ == "__main__":
    main()