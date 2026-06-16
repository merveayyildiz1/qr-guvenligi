import requests


class AnalyzerServiceError(Exception):
    pass


def analyze_url(url: str) -> dict:
    try:
        response = requests.post(
            "http://127.0.0.1:5001/analyze",
            json={"url": url},
            timeout=10,
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        raise AnalyzerServiceError(
            f"Analiz servisine bağlanılamadı: {error}"
        ) from error