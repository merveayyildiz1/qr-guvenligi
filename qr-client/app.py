import streamlit as st

from analyzer_client import AnalyzerServiceError, analyze_url
from qr_reader import QRCodeReadError, read_qr_code
from ui.result_view import render_analysis_result
from ui.styles import apply_global_styles
from ui.upload_view import render_upload_section


st.set_page_config(
    page_title="QR Güvenlik Analizi",
    layout="centered",
)

apply_global_styles()

image = render_upload_section()

if image is not None:
    if st.button(
        "QR Kodu Analiz Et",
        use_container_width=True,
    ):
        try:
            with st.spinner("QR kod ve bağlantı analiz ediliyor..."):
                url = read_qr_code(image)
                result = analyze_url(url)

            render_analysis_result(result)

        except QRCodeReadError as error:
            st.error(str(error))

        except AnalyzerServiceError as error:
            st.error(str(error))

        except Exception as error:
            st.error(f"Beklenmeyen hata: {error}")