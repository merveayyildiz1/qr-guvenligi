from analyzer_client import AnalyzerServiceError, analyze_url


try:
    result = analyze_url("http://www.murbay.com")

    print("URL:", result["url"])
    print("Risk puanı:", result["risk_score"])
    print("Risk seviyesi:", result["risk_level"])

except AnalyzerServiceError as error:
    print(error)