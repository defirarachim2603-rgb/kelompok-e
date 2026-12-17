import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
from io import BytesIO

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="US Recession Probability Tracker",
    page_icon="📉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - MODERN FINANCIAL DESIGN
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #f4f8ff, #f9f7ff, #ffffff);
    color: #172554;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #eaf2ff, #f5f0ff);
}

[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background:
    radial-gradient(circle at 85% 20%, rgba(139,92,246,.5), transparent 32%),
    linear-gradient(120deg, #102c70 0%, #2563eb 55%, #7161d9 100%);
    border-radius: 28px;
    padding: 48px 45px;
    color: white;
    min-height: 330px;
    box-shadow: 0 18px 45px rgba(37,99,235,.20);
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "US";
    position: absolute;
    right: 30px;
    bottom: -65px;
    font-family: Manrope;
    font-weight: 800;
    font-size: 220px;
    color: rgba(255,255,255,.07);
}

.hero-label {
    color: #bfdbfe;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: 800;
}

.hero h1 {
    font-family: Manrope;
    font-size: clamp(32px, 4vw, 53px);
    line-height: 1.12;
    font-weight: 800;
    color: white;
    margin-top: 17px;
    margin-bottom: 15px;
    max-width: 780px;
}

.hero p {
    font-size: 16px;
    line-height: 1.8;
    color: #e0ecff;
    max-width: 730px;
}

.hero-pill {
    display: inline-block;
    padding: 9px 15px;
    margin: 12px 5px 0 0;
    border-radius: 30px;
    background: rgba(255,255,255,.13);
    border: 1px solid rgba(255,255,255,.25);
    color: white;
    font-size: 12px;
}

.section-label {
    color: #2563eb;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

.section-title {
    color: #172554;
    font-family: Manrope;
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 5px;
}

.section-description {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 22px;
}

.kpi-card {
    background: white;
    padding: 22px;
    border-radius: 20px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.06);
    min-height: 140px;
}

.kpi-label {
    color: #64748b;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.kpi-value {
    font-family: Manrope;
    font-size: 29px;
    font-weight: 800;
    color: #172554;
    margin-top: 10px;
}

.kpi-note {
    color: #94a3b8;
    font-size: 11px;
    margin-top: 4px;
}

.info-card {
    background: white;
    border-radius: 20px;
    padding: 23px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.05);
    min-height: 190px;
}

.info-card h3 {
    color: #172554;
    font-size: 17px;
    font-weight: 800;
}

.info-card p {
    color: #64748b;
    font-size: 13px;
    line-height: 1.8;
}

.info-icon {
    font-size: 30px;
    margin-bottom: 12px;
}

.why-box {
    background: linear-gradient(110deg, #e8f2ff, #f0eaff);
    border: 1px solid #dce8ff;
    padding: 26px;
    border-radius: 22px;
}

.why-box h3 {
    color: #172554;
}

.why-box p {
    color: #475569;
    line-height: 1.9;
}

.footer {
    text-align: center;
    padding: 30px;
    color: #94a3b8;
    font-size: 11px;
    line-height: 1.8;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 15px;
    border: 1px solid #e5edfa;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. SIDEBAR
# ============================================================

st.sidebar.markdown("""
# 📊 ECONOMIC OUTLOOK

### US Recession Tracker

An interactive platform to explore US recession risk and macroeconomic conditions.

---
""")

st.sidebar.markdown("### 📁 DATA MANAGEMENT")

st.sidebar.caption(
    "Pastikan keenam file CSV berada di folder yang sama dengan app.py "
    "atau upload melalui menu berikut."
)

uploaded_files = st.sidebar.file_uploader(
    "Upload CSV datasets",
    type=["csv"],
    accept_multiple_files=True
)

# ============================================================
# 4. DATA LOADING
# ============================================================

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

FILE_NAMES = [
    "recession_probability.csv",
    "yield_curve.csv",
    "macro_indicators.csv",
    "gdp_growth.csv",
    "credit_spreads.csv",
    "macro_news_sentiment.csv"
]

uploaded_dict = {f.name: f for f in uploaded_files} if uploaded_files else {}

@st.cache_data
def read_csv_bytes(file_bytes):
    return pd.read_csv(BytesIO(file_bytes))

def load_dataset(filename):
    if filename in uploaded_dict:
        return read_csv_bytes(uploaded_dict[filename].getvalue())

    possible_paths = [
        BASE_DIR / filename,
        BASE_DIR / "data" / filename,
        Path.cwd() / filename,
        Path.cwd() / "data" / filename
    ]

    for path in possible_paths:
        if path.exists():
            return pd.read_csv(path)

    return None

datasets = {filename: load_dataset(filename) for filename in FILE_NAMES}

rp = datasets["recession_probability.csv"]

if rp is None:
    st.error(
        "File recession_probability.csv belum ditemukan. "
        "Upload file tersebut melalui sidebar atau letakkan "
        "di folder yang sama dengan app.py."
    )
    st.stop()

# ============================================================
# 5. DATA PREPARATION
# ============================================================

def prepare_data(df):
    if df is None:
        return None
    df = df.copy()
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.dropna(subset=["date"])
        df = df.sort_values("date")
    return df

rp = prepare_data(rp)
yc = prepare_data(datasets["yield_curve.csv"])
macro = prepare_data(datasets["macro_indicators.csv"])
gdp = prepare_data(datasets["gdp_growth.csv"])
credit = prepare_data(datasets["credit_spreads.csv"])
news = prepare_data(datasets["macro_news_sentiment.csv"])

if "recession_probability" not in rp.columns:
    st.error("Kolom recession_probability tidak ditemukan dalam dataset.")
    st.stop()

rp["recession_probability"] = pd.to_numeric(
    rp["recession_probability"], errors="coerce"
)

valid_rp = rp.dropna(subset=["recession_probability"])

if valid_rp.empty:
    st.error("Tidak ada data probabilitas resesi yang valid.")
    st.stop()

latest = valid_rp.iloc[-1]
latest_date = latest["date"]
probability = float(latest["recession_probability"])
risk_tier = str(latest.get("risk_tier", "Not Available")).title()
historical_min = valid_rp["recession_probability"].min()
historical_max = valid_rp["recession_probability"].max()
total_observations = len(valid_rp)
start_date = valid_rp["date"].min()
end_date = valid_rp["date"].max()

# ============================================================
# 6. HERO SECTION
# ============================================================

st.markdown("""
<div class="hero">
<div class="hero-label">ECONOMIC INTELLIGENCE PLATFORM &nbsp; | &nbsp; UNITED STATES</div>
<h1>US Recession<br>Probability Tracker</h1>
<p>Understanding economic uncertainty through data. Explore the probability of a US recession by examining financial markets, macroeconomic indicators, GDP growth, credit conditions, and economic news sentiment.</p>
<span class="hero-pill">📈 2000 – Present</span>
<span class="hero-pill">📊 Data Driven Analysis</span>
<span class="hero-pill">🌎 US Economy</span>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 7. LATEST ECONOMIC SNAPSHOT
# ============================================================

st.markdown("""
<div class="section-label">MARKET OVERVIEW</div>
<div class="section-title">The Latest Economic Snapshot</div>
<div class="section-description">A quick overview of the current recession probability and historical risk conditions.</div>
""", unsafe_allow_html=True)

def create_kpi(label, value, note, color="#172554"):
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">{label}</div>
<div class="kpi-value" style="color:{color}">{value}</div>
<div class="kpi-note">{note}</div>
</div>
""", unsafe_allow_html=True)

risk_colors = {
    "Low": "#16a34a",
    "Moderate": "#d97706",
    "Elevated": "#ea580c",
    "High": "#dc2626"
}

risk_color = risk_colors.get(risk_tier, "#64748b")

c1, c2, c3, c4 = st.columns(4)

with c1:
    create_kpi(
        "RECESSION PROBABILITY",
        f"{probability:.2f}%",
        "Latest available model estimate",
        "#2563eb"
    )

with c2:
    create_kpi(
        "CURRENT RISK LEVEL",
        risk_tier,
        "Based on dataset risk_tier",
        risk_color
    )

with c3:
    create_kpi(
        "HISTORICAL RANGE",
        f"{historical_min:.1f}% – {historical_max:.1f}%",
        "Minimum and maximum probability",
        "#7c3aed"
    )

with c4:
    create_kpi(
        "TOTAL OBSERVATIONS",
        f"{total_observations:,}",
        f"{start_date:%b %Y} – {end_date:%b %Y}",
        "#0891b2"
    )

st.caption(
    f"Latest dataset observation: {latest_date:%d %B %Y}. "
    "Values are taken from the uploaded dataset."
)

# ============================================================
# 8. RECESSION PROBABILITY CHART
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">HISTORICAL ANALYSIS</div>
<div class="section-title">US Recession Probability Over Time</div>
<div class="section-description">Track the evolution of recession risk from 2000 to the latest observation in the dataset.</div>
""", unsafe_allow_html=True)

chart = go.Figure()

chart.add_hrect(y0=0, y1=30, fillcolor="#dcfce7", opacity=0.55, line_width=0)
chart.add_hrect(y0=30, y1=50, fillcolor="#fef3c7", opacity=0.45, line_width=0)
chart.add_hrect(y0=50, y1=70, fillcolor="#ffedd5", opacity=0.45, line_width=0)
chart.add_hrect(y0=70, y1=100, fillcolor="#fee2e2", opacity=0.5, line_width=0)

chart.add_trace(
    go.Scatter(
        x=valid_rp["date"],
        y=valid_rp["recession_probability"],
        mode="lines",
        name="Recession Probability",
        line=dict(color="#2563eb", width=3),
        fill="tozeroy",
        fillcolor="rgba(37,99,235,0.09)",
        hovertemplate="<b>%{x|%B %Y}</b><br>Probability: %{y:.2f}%<extra></extra>"
    )
)

chart.add_trace(
    go.Scatter(
        x=[latest_date],
        y=[probability],
        mode="markers",
        name="Latest Observation",
        marker=dict(color="#f97316", size=13, line=dict(color="white", width=2))
    )
)

chart.update_layout(
    height=430,
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(family="DM Sans", color="#475569"),
    margin=dict(l=20, r=20, t=35, b=20),
    xaxis=dict(title="Year", showgrid=False),
    yaxis=dict(title="Recession Probability (%)", range=[0, 100], gridcolor="#e9eff8"),
    legend=dict(orientation="h", y=1.12),
    hovermode="x unified"
)

st.plotly_chart(chart, use_container_width=True, config={"displayModeBar": False})

st.caption(
    "Note: Background color bands are visual reference zones, "
    "not official recession thresholds or model classifications."
)

# ============================================================
# 9. WHAT DOES THIS WEBSITE TRACK?
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">WHAT WE ANALYZE</div>
<div class="section-title">Six Key Economic Dimensions</div>
<div class="section-description">A recession cannot be understood through one indicator alone. This tracker brings together multiple economic signals.</div>
""", unsafe_allow_html=True)

features = [
    ("📉", "Yield Curve", "Examines the relationship between long-term and short-term Treasury yields. Yield curve inversion can provide an important warning signal."),
    ("👥", "Labor Market", "Monitors unemployment rates, initial jobless claims, and Sahm Rule-related indicators to understand changes in employment conditions."),
    ("🏭", "Macroeconomic Indicators", "Tracks inflation, consumer sentiment, retail sales, industrial production, money supply, and other important economic variables."),
    ("📊", "GDP Growth", "Evaluates quarterly economic growth and identifies periods of economic contraction using GDP-related indicators."),
    ("💳", "Credit Spreads", "Measures differences in corporate bond yields to understand credit risk and financial market stress."),
    ("📰", "News Sentiment", "Explores economic news sentiment to identify recession-risk narratives and potential recovery signals.")
]

cols = st.columns(3)

for i, (icon, title, description) in enumerate(features):
    with cols[i % 3]:
        st.markdown(f"""
<div class="info-card">
<div class="info-icon">{icon}</div>
<h3>{title}</h3>
<p>{description}</p>
</div>
""", unsafe_allow_html=True)
    if i % 3 == 2:
        st.write("")

# ============================================================
# 10. ECONOMIC INDICATOR SNAPSHOT
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">ECONOMIC SIGNALS</div>
<div class="section-title">Behind the Probability</div>
<div class="section-description">Selected economic indicators from the latest available observation in the recession probability dataset.</div>
""", unsafe_allow_html=True)

def metric_from_latest(column, label, suffix="", decimals=2):
    value = latest.get(column)
    if pd.isna(value):
        st.metric(label, "N/A")
    else:
        st.metric(label, f"{float(value):,.{decimals}f}{suffix}")

m1, m2, m3 = st.columns(3)
with m1:
    metric_from_latest("t10y2y", "10Y – 2Y Treasury Spread", " pp")
with m2:
    metric_from_latest("t10y3m", "10Y – 3M Treasury Spread", " pp")
with m3:
    metric_from_latest("gdp_growth_qoq_ann", "GDP Growth (Annualized)", "%")

m4, m5, m6 = st.columns(3)
with m4:
    metric_from_latest("unemployment_rate", "Unemployment Rate", "%")
with m5:
    metric_from_latest("cpi_yoy_pct", "CPI Inflation (YoY)", "%")
with m6:
    metric_from_latest("consumer_sentiment", "Consumer Sentiment", "", 1)

# ============================================================
# 11. WHY IS THIS WEBSITE IMPORTANT?
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">WHY IT MATTERS</div>
<div class="section-title">Why Should You Read This Website?</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.3, 1])

with left:
    st.markdown("""
<div class="why-box">
<h3>Understanding the Economy Before It Changes.</h3>
<p>Economic recessions rarely happen without warning. Changes in financial markets, employment, production, inflation, and consumer confidence may provide important signals about the direction of the economy.</p>
<p>This website combines multiple economic indicators into one analytical platform, allowing readers to explore historical trends and understand how recession risks develop over time.</p>
<p><b>What makes this website valuable?</b></p>
<p>✓ Historical comparison from 2000 to present.<br>
✓ Multiple economic indicators in one platform.<br>
✓ Interactive visualizations and data exploration.<br>
✓ Better understanding of economic warning signals.<br>
✓ Support for economic research and informed discussion.</p>
</div>
""", unsafe_allow_html=True)

with right:
    st.markdown("""
<div class="info-card" style="min-height:100%;">
<div class="info-icon">🌎</div>
<h3>The Bigger Picture</h3>
<p>The United States economy plays an important role in the global financial system.</p>
<p>A slowdown in the US economy can influence international trade, financial markets, investment flows, and global economic confidence.</p>
<p>Understanding recession probability is therefore relevant not only to economists, but also to researchers, students, businesses, and financial market observers.</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 12. NEWS SENTIMENT OVERVIEW
# ============================================================

if news is not None and "sentiment_cat" in news.columns:
    st.write("")
    st.write("")

    st.markdown("""
<div class="section-label">ECONOMIC NEWS</div>
<div class="section-title">What Is the News Sentiment Saying?</div>
<div class="section-description">A quick overview of the sentiment categories contained in the economic news dataset.</div>
""", unsafe_allow_html=True)

    sentiment_counts = (
        news["sentiment_cat"]
        .fillna("Unknown")
        .astype(str)
        .str.title()
        .value_counts()
        .reset_index()
    )
    sentiment_counts.columns = ["Sentiment", "Articles"]

    fig_sentiment = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Articles",
        hole=0.60,
        color_discrete_sequence=["#2563eb", "#8b5cf6", "#06b6d4", "#f59e0b", "#94a3b8"]
    )
    fig_sentiment.update_layout(
        height=330,
        paper_bgcolor="white",
        font=dict(family="DM Sans"),
        legend_title_text="News Sentiment"
    )
    st.plotly_chart(fig_sentiment, use_container_width=True)

    if "title" in news.columns:
        st.markdown("#### Latest Economic Headlines")
        display_cols = [c for c in ["date", "source", "title", "sentiment_cat"] if c in news.columns]
        recent_news = news.sort_values("date", ascending=False).head(5)
        st.dataframe(recent_news[display_cols], use_container_width=True, hide_index=True)

# ============================================================
# 13. DATA COVERAGE
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">DATA OVERVIEW</div>
<div class="section-title">Our Data Coverage</div>
<div class="section-description">The supporting datasets used in this economic tracker.</div>
""", unsafe_allow_html=True)

data_summary = []
for filename, df in datasets.items():
    if df is not None:
        data_summary.append({
            "Dataset": filename,
            "Observations": f"{len(df):,}",
            "Status": "Available"
        })
    else:
        data_summary.append({
            "Dataset": filename,
            "Observations": "-",
            "Status": "Not uploaded"
        })

st.dataframe(pd.DataFrame(data_summary), use_container_width=True, hide_index=True)

# ============================================================
# 14. DISCLAIMER
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="why-box">
<h3>⚠️ Important Disclaimer</h3>
<p>This website is developed for educational, analytical, and research purposes. The recession probability displayed is based on the supplied dataset and its underlying model.</p>
<p>Probability estimates should not be interpreted as guaranteed predictions of future economic conditions. Economic indicators may be revised, delayed, or affected by changes in data availability and methodology.</p>
<p>This platform does not provide financial or investment advice.</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 15. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
<b>US RECESSION PROBABILITY TRACKER</b><br>
Understanding Economic Uncertainty Through Data.<br><br>
Historical Economic Analysis | 2000 – Present<br>
Developed with Python, Streamlit, Pandas & Plotly
</div>
""", unsafe_allow_html=True)