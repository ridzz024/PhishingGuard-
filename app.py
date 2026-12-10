import streamlit as st

from url_scanner import analyze_url


st.set_page_config(
    page_title="PhishGuard | Website checker",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(ellipse at 50% 0%, rgba(34, 197, 94, 0.12), transparent 48%),
            #080c09;
        color: #e8f1eb;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 900px;
        padding: 2rem 1.5rem 3rem;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stDeployButton"], #MainMenu, footer {
        display: none;
    }
    .brand {
        align-items: center;
        display: flex;
        gap: 0.75rem;
        font-size: 1.05rem;
        font-weight: 700;
    }
    .brand-mark {
        align-items: center;
        background: linear-gradient(145deg, #4ade80, #16a34a);
        border-radius: 0.75rem;
        color: #07110a;
        display: inline-flex;
        font-size: 0.8rem;
        height: 2.4rem;
        justify-content: center;
        letter-spacing: -0.05em;
        width: 2.4rem;
    }
    .brand-badge {
        background: rgba(34, 197, 94, 0.08);
        border: 1px solid rgba(74, 222, 128, 0.2);
        border-radius: 999px;
        color: #86efac;
        font-size: 0.7rem;
        letter-spacing: 0.08em;
        margin-left: auto;
        padding: 0.35rem 0.65rem;
    }
    .hero {
        padding: 4rem 0 2.2rem;
        text-align: center;
    }
    .hero-kicker {
        color: #86efac;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }
    .hero h1 {
        color: #f0fdf4;
        font-size: clamp(2.3rem, 6vw, 3.8rem);
        letter-spacing: -0.04em;
        line-height: 1.1;
        margin: 0.8rem 0;
    }
    .hero p {
        color: #a7b6aa;
        font-size: 1.05rem;
        line-height: 1.6;
        margin: 0 auto;
        max-width: 620px;
    }
    [data-testid="stForm"] {
        background: linear-gradient(145deg, rgba(20, 29, 22, 0.96), rgba(13, 19, 15, 0.96));
        border: 1px solid rgba(74, 222, 128, 0.2);
        border-radius: 1.1rem;
        box-shadow: 0 1.2rem 3rem rgba(0, 0, 0, 0.22);
        padding: 1.25rem;
    }
    [data-testid="stTextInput"] input {
        background: #0a100c;
        border: 1px solid #29382d;
        border-radius: 0.7rem;
        color: #f0fdf4;
        min-height: 3.1rem;
    }
    [data-testid="stTextInput"] input:focus {
        border-color: #4ade80;
        box-shadow: 0 0 0 1px #4ade80;
    }
    [data-testid="stFormSubmitButton"] button {
        background: linear-gradient(100deg, #22c55e, #4ade80) !important;
        border: 0 !important;
        border-radius: 0.7rem;
        color: #07110a !important;
        min-height: 3.1rem;
        font-weight: 700;
        transition: filter 150ms ease, transform 150ms ease;
    }
    [data-testid="stFormSubmitButton"] button:hover {
        filter: brightness(1.08);
        transform: translateY(-1px);
    }
    .result-card {
        background: #101711;
        border: 1px solid #29382d;
        border-radius: 1rem;
        margin: 1.25rem 0 0.8rem;
        padding: 1.35rem 1.5rem;
    }
    .result-top {
        align-items: center;
        display: flex;
        gap: 1rem;
        justify-content: space-between;
    }
    .result-kicker {
        color: #93a497;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }
    .result-verdict {
        color: #f0fdf4;
        font-size: 1.45rem;
        font-weight: 700;
        margin-top: 0.2rem;
    }
    .result-description {
        color: #a7b6aa;
        line-height: 1.5;
        margin-top: 0.25rem;
    }
    .score-badge {
        background: rgba(74, 222, 128, 0.1);
        border: 1px solid rgba(74, 222, 128, 0.22);
        border-radius: 0.8rem;
        color: #86efac;
        flex: 0 0 auto;
        min-width: 5.2rem;
        padding: 0.65rem 0.8rem;
        text-align: center;
    }
    .score-value {
        font-size: 1.35rem;
        font-weight: 700;
    }
    .score-label {
        color: #a7b6aa;
        font-size: 0.7rem;
    }
    .risk-track {
        background: #26332a;
        border-radius: 999px;
        height: 0.4rem;
        margin-top: 1.2rem;
        overflow: hidden;
    }
    .risk-fill {
        background: linear-gradient(90deg, #22c55e, #86efac);
        border-radius: inherit;
        height: 100%;
    }
    .result-high {
        border-color: rgba(248, 113, 113, 0.45);
    }
    .result-high .score-badge {
        background: rgba(248, 113, 113, 0.1);
        border-color: rgba(248, 113, 113, 0.3);
        color: #fca5a5;
    }
    .result-high .risk-fill {
        background: linear-gradient(90deg, #f97316, #ef4444);
    }
    .result-some {
        border-color: rgba(250, 204, 21, 0.35);
    }
    .result-some .score-badge {
        background: rgba(250, 204, 21, 0.08);
        border-color: rgba(250, 204, 21, 0.25);
        color: #fde047;
    }
    .result-some .risk-fill {
        background: linear-gradient(90deg, #84cc16, #facc15);
    }
    .disclaimer {
        border-top: 1px solid rgba(148, 163, 184, 0.12);
        color: #829287;
        font-size: 0.82rem;
        line-height: 1.5;
        margin-top: 2rem;
        padding-top: 1.1rem;
        text-align: center;
    }
    @media (max-width: 640px) {
        [data-testid="stMainBlockContainer"] {
            padding: 1.25rem 1rem 2rem;
        }
        .hero {
            padding: 3rem 0 1.6rem;
        }
        [data-testid="stForm"] {
            padding: 0.9rem;
        }
        .result-card {
            padding: 1.1rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="brand"><span class="brand-mark">PG</span><span>PhishGuard</span>'
    '<span class="brand-badge">URL SECURITY CHECK</span></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="hero">'
    '<div class="hero-kicker">A smarter first check</div>'
    '<h1>Check a website<br>before you click</h1>'
    '<p>Scan a web address for common phishing signals and make a more informed '
    'decision before you visit.</p>'
    "</div>",
    unsafe_allow_html=True,
)

with st.form("url_scan"):
    url = st.text_input(
        "Website URL",
        placeholder="Paste or type a website address, e.g. https://example.com",
        label_visibility="collapsed",
    )
    scan = st.form_submit_button(
        "Check website",
        type="primary",
        use_container_width=True,
    )

if scan:
    try:
        assessment = analyze_url(url)
    except ValueError as exc:
        st.error(str(exc))
    else:
        if assessment.level == "High":
            result_class = "result-high"
            verdict = "Likely phishing"
            description = "Several warning signs were found. Avoid entering passwords or personal information."
        elif assessment.level == "Some":
            result_class = "result-some"
            verdict = "Suspicious"
            description = "Some warning signs were found. Verify the domain carefully before proceeding."
        else:
            result_class = "result-low"
            verdict = "Likely legitimate"
            description = "No obvious URL warning signs were detected. The website itself is not verified."

        st.markdown(
            f'<div class="result-card {result_class}">'
            '<div class="result-top"><div>'
            '<div class="result-kicker">Website assessment</div>'
            f'<div class="result-verdict">{verdict}</div>'
            f'<div class="result-description">{description}</div>'
            '</div><div class="score-badge">'
            f'<div class="score-value">{assessment.score}<span style="font-size:.85rem">/10</span></div>'
            '<div class="score-label">URL risk</div></div></div>'
            f'<div class="risk-track"><div class="risk-fill" style="width:{assessment.score * 10}%"></div></div>'
            '</div>',
            unsafe_allow_html=True,
        )

        st.caption(f"Checked address: {assessment.normalized_url}")
        if assessment.indicators:
            st.markdown("#### Warning signs found")
            for indicator in assessment.indicators:
                st.markdown(f"- {indicator}")
        else:
            st.caption("No URL-based warning signs were detected.")

st.markdown(
    '<div class="disclaimer">This quick check analyzes the URL only. It does not '
    'open or verify the website, and its result is not a guarantee of safety.</div>',
    unsafe_allow_html=True,
)
