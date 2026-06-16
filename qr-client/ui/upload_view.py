from html import escape

import streamlit as st
from PIL import Image, UnidentifiedImageError


def render_upload_section() -> Image.Image | None:
    st.markdown(
        '<div class="hero">'
        '<div class="hero-label">QR URL Güvenlik Analizi</div>'
        '<h1 class="hero-title">QR kod bağlantısını kontrol edin</h1>'
        '<p class="hero-description">'
        'Analiz etmek istediğiniz QR kod görselini yükleyin. '
        'Kod içerisindeki bağlantı okunarak güvenlik kontrollerinden geçirilir.'
        '</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="upload-section-title">QR kod görseli</div>'
        '<div class="upload-section-description">'
        'PNG, JPG veya JPEG formatında bir dosya seçin.'
        '</div>',
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        "QR kod görseli",
        type=["png", "jpg", "jpeg"],
        key="qr_image_uploader",
        label_visibility="collapsed",
    )

    if uploaded_file is None:
        st.markdown(
            '<div class="upload-hint">'
            'Henüz bir dosya seçilmedi.'
            '</div>',
            unsafe_allow_html=True,
        )
        return None

    try:
        image = Image.open(uploaded_file)
        image.load()
        image = image.convert("RGB")

    except (UnidentifiedImageError, OSError) as error:
        st.error(f"Görsel açılamadı: {error}")
        return None

    file_size_kb = uploaded_file.size / 1024
    file_name = escape(uploaded_file.name)

    preview_column, info_column = st.columns(
        [1, 1.8],
        vertical_alignment="center",
    )

    with preview_column:
        st.image(
            image,
            width=220,
        )

    with info_column:
        st.markdown(
            f'<div class="file-info-card">'
            f'<div class="file-info-label">Yüklenen dosya</div>'
            f'<div class="file-info-name">{file_name}</div>'
            f'<div class="file-info-meta">{file_size_kb:.1f} KB</div>'
            f'<div class="file-info-note">'
            f'Görsel analiz edilmeye hazır.'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    return image