import streamlit as st


def apply_global_styles() -> None:
    st.markdown(
        """
<style>
:root {
    --page: #f4f7fb;
    --surface: #ffffff;
    --surface-muted: #f8fafc;
    --text: #172033;
    --muted: #667085;
    --border: #dbe3ef;
    --primary: #2d68c4;
    --primary-dark: #23529b;
    --success: #157347;
    --warning: #b7791f;
    --danger: #b42318;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(45, 104, 196, 0.10), transparent 30rem),
        var(--page);
}

.block-container {
    max-width: 920px;
    padding-top: 2.5rem;
    padding-bottom: 4rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu,
footer {
    visibility: hidden;
}

html,
body,
.stApp {
    color: var(--text);
    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif;
}

.hero {
    margin-bottom: 1.5rem;
}

.hero-label {
    color: var(--primary);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0;
    margin-bottom: 0.45rem;
    text-transform: uppercase;
}

.hero-title {
    color: var(--text);
    font-size: 2.35rem;
    font-weight: 760;
    line-height: 1.12;
    letter-spacing: 0;
    margin: 0;
}

.hero-description {
    color: var(--muted);
    font-size: 1rem;
    line-height: 1.65;
    margin: 0.9rem 0 0;
    max-width: 46rem;
}

.panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    box-shadow: 0 14px 34px rgba(15, 23, 42, 0.06);
    margin-bottom: 1.25rem;
    padding: 1.25rem;
}

.panel-title {
    color: var(--text);
    font-size: 1rem;
    font-weight: 700;
    margin: 0;
}

.panel-description {
    color: var(--muted);
    font-size: 0.9rem;
    line-height: 1.55;
    margin: 0.35rem 0 0;
}

.preview-copy {
    color: var(--muted);
    font-size: 0.9rem;
    line-height: 1.55;
    padding-top: 0.2rem;
}

[data-testid="stImage"] img {
    border: 1px solid var(--border);
    border-radius: 8px;
}

.stButton > button {
    background: var(--primary);
    border: 1px solid var(--primary);
    border-radius: 8px;
    box-shadow: 0 10px 22px rgba(45, 104, 196, 0.22);
    color: #ffffff;
    font-size: 0.96rem;
    font-weight: 700;
    min-height: 3rem;
}

.stButton > button:hover {
    background: var(--primary-dark);
    border-color: var(--primary-dark);
    color: #ffffff;
}

.result-header {
    align-items: stretch;
    display: grid;
    gap: 0.85rem;
    grid-template-columns: 1fr 10rem;
    margin-bottom: 1rem;
}

.risk-box,
.score-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
}

.metric-label {
    color: var(--muted);
    font-size: 0.8rem;
    font-weight: 700;
    margin-bottom: 0.35rem;
    text-transform: uppercase;
}

.metric-value {
    color: var(--text);
    font-size: 1.55rem;
    font-weight: 780;
    line-height: 1.15;
}

.score-value {
    color: var(--primary);
    font-size: 1.8rem;
    font-weight: 800;
    line-height: 1;
}

.url-box {
    background: #0f172a;
    border-radius: 8px;
    color: #e2e8f0;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.88rem;
    line-height: 1.55;
    margin: 0.65rem 0 1.2rem;
    overflow-wrap: anywhere;
    padding: 0.85rem 1rem;
}

.check-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 4px solid var(--primary);
    border-radius: 8px;
    margin-bottom: 0.85rem;
    min-height: 9.5rem;
    padding: 0.95rem 1rem;
}

.check-card.safe {
    border-left-color: var(--success);
}

.check-card.warning {
    border-left-color: var(--warning);
}

.check-card.risk {
    border-left-color: var(--danger);
}

.check-topline {
    align-items: center;
    display: flex;
    gap: 0.75rem;
    justify-content: space-between;
}

.check-name {
    color: var(--text);
    font-size: 1.02rem;
    font-weight: 720;
}

.status-pill {
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 750;
    padding: 0.18rem 0.55rem;
    white-space: nowrap;
}

.status-pill.safe {
    background: #e8f5ee;
    color: var(--success);
}

.status-pill.warning {
    background: #fff6df;
    color: var(--warning);
}

.status-pill.risk {
    background: #fee4e2;
    color: var(--danger);
}

.check-message,
.check-meta {
    color: var(--muted);
    font-size: 0.95rem;
    line-height: 1.55;
    margin-top: 0.45rem;
}

.score-emphasis {
    color: var(--text);
    font-weight: 760;
}

.recommendation-list {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.9rem 1rem;
}

.recommendation-item {
    color: var(--text);
    font-size: 0.97rem;
    line-height: 1.6;
    padding: 0.35rem 0;
}

@media (max-width: 700px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
        padding-top: 1.6rem;
    }

    .hero-title {
        font-size: 1.85rem;
    }

    .panel {
        padding: 1rem;
    }

    .check-topline {
        display: block;
    }

    .preview-copy {
        margin-top: 0.75rem;
    }

    .result-header {
        grid-template-columns: 1fr;
    }

    .status-pill {
        display: inline-block;
        margin-top: 0.55rem;
    }
}

.upload-section-title {
    color: var(--text);
    font-size: 1rem;
    font-weight: 720;
    margin-bottom: 0.25rem;
}

.upload-section-description {
    color: var(--muted);
    font-size: 0.9rem;
    margin-bottom: 0.75rem;
}

[data-testid="stFileUploader"] {
    margin-bottom: 1rem;
}

[data-testid="stFileUploaderDropzone"] {
    background: rgba(255, 255, 255, 0.78);
    border: 1.5px dashed #aebdd2;
    border-radius: 8px;
    min-height: 7rem;
    padding: 1rem;
}

[data-testid="stFileUploaderDropzone"]:hover {
    background: #ffffff;
    border-color: var(--primary);
}

[data-testid="stFileUploaderDropzone"] button {
    background: #ffffff;
    border: 1px solid #cdd7e5;
    border-radius: 7px;
    color: var(--primary);
    font-weight: 700;
}

[data-testid="stFileUploaderDropzone"] button:hover {
    border-color: var(--primary);
    color: var(--primary-dark);
}

.upload-hint {
    color: var(--muted);
    font-size: 0.86rem;
    margin: -0.35rem 0 1rem;
}

.file-info-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    min-height: 11rem;
    padding: 1.2rem 1.3rem;
}

.file-info-label {
    color: var(--muted);
    font-size: 0.75rem;
    font-weight: 700;
    margin-bottom: 0.45rem;
    text-transform: uppercase;
}

.file-info-name {
    color: var(--text);
    font-size: 1.05rem;
    font-weight: 750;
    overflow-wrap: anywhere;
}

.file-info-meta {
    color: var(--primary);
    font-size: 0.9rem;
    font-weight: 700;
    margin-top: 0.3rem;
}

.file-info-note {
    color: var(--muted);
    font-size: 0.9rem;
    line-height: 1.55;
    margin-top: 1rem;
}

[data-testid="stImage"] {
    display: flex;
    justify-content: center;
}

[data-testid="stImage"] img {
    background: #ffffff;
    max-height: 220px;
    object-fit: contain;
    padding: 0.6rem;
}

@media (max-width: 700px) {
    .file-info-card {
        min-height: auto;
        margin-top: 0.5rem;
    }
}

</style>
        """,
        unsafe_allow_html=True,
    )
