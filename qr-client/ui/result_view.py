from html import escape

import streamlit as st


STATUS_LABELS = {
    "safe": "Güvenli",
    "warning": "Uyarı",
    "risk": "Riskli",
}


def render_analysis_result(result: dict) -> None:
    risk_level = escape(str(result.get("risk_level", "Bilinmiyor")))
    risk_score = escape(str(result.get("risk_score", 0)))
    url = escape(str(result.get("url", "")))

    st.markdown("## Analiz Sonucu")

    summary_html = (
        '<div class="result-header">'
        '<div class="risk-box">'
        '<div class="metric-label">Risk seviyesi</div>'
        f'<div class="metric-value">{risk_level}</div>'
        '</div>'
        '<div class="score-box">'
        '<div class="metric-label">Puan</div>'
        f'<div class="score-value">{risk_score}</div>'
        '</div>'
        '</div>'
    )

    st.markdown(
        summary_html,
        unsafe_allow_html=True,
    )

    st.markdown("### Tespit Edilen URL")

    st.markdown(
        f'<div class="url-box">{url}</div>',
        unsafe_allow_html=True,
    )

    st.markdown("### Güvenlik Kontrolleri")

    checks = result.get("checks", [])

    for index in range(0, len(checks), 2):
        columns = st.columns(2)

        for column, check in zip(
            columns,
            checks[index:index + 2],
        ):
            status = str(check.get("status", "warning"))
            safe_status = (
                status
                if status in STATUS_LABELS
                else "warning"
            )

            status_label = STATUS_LABELS.get(
                status,
                "Bilinmiyor",
            )

            name = escape(
                str(check.get("name", "Kontrol"))
            )
            message = escape(
                str(check.get("message", ""))
            )
            score = escape(
                str(check.get("score", 0))
            )

            card_html = (
                f'<div class="check-card {safe_status}">'
                '<div class="check-topline">'
                f'<div class="check-name">{name}</div>'
                f'<div class="status-pill {safe_status}">'
                f'{status_label}'
                '</div>'
                '</div>'
                f'<div class="check-message">{message}</div>'
                '<div class="check-meta">'
                'Risk katkısı: '
                f'<span class="score-emphasis">{score} puan</span>'
                '</div>'
                '</div>'
            )

            with column:
                st.markdown(
                    card_html,
                    unsafe_allow_html=True,
                )

    recommendations = result.get("recommendations", [])

    st.markdown("### Güvenlik Önerileri")

    if recommendations:
        recommendation_items = "".join(
            (
                '<div class="recommendation-item">'
                f'{escape(str(recommendation))}'
                '</div>'
            )
            for recommendation in recommendations
        )
    else:
        recommendation_items = (
            '<div class="recommendation-item">'
            'Bağlantıyı açmadan önce alan adını kontrol edin. '
            'Şüpheli sayfalarda kişisel veya finansal '
            'bilgilerinizi paylaşmayın.'
            '</div>'
        )

    recommendation_html = (
        '<div class="recommendation-list">'
        f'{recommendation_items}'
        '</div>'
    )

    st.markdown(
        recommendation_html,
        unsafe_allow_html=True,
    )