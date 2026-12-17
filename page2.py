import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from io import BytesIO

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Data Explorer | US Recession Probability Tracker",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - MODERN FINANCIAL DESIGN (MATCHING PAGE 1)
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
    padding: 42px 45px;
    color: white;
    box-shadow: 0 18px 45px rgba(37,99,235,.20);
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "DATA";
    position: absolute;
    right: 28px;
    bottom: -55px;
    font-family: Manrope;
    font-weight: 800;
    font-size: 175px;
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
    font-size: clamp(30px, 3.8vw, 48px);
    line-height: 1.14;
    font-weight: 800;
    color: white;
    margin-top: 14px;
    margin-bottom: 12px;
    max-width: 780px;
}

.hero p {
    font-size: 16px;
    line-height: 1.75;
    color: #e0ecff;
    max-width: 760px;
}

.hero-pill {
    display: inline-block;
    padding: 8px 15px;
    margin: 12px 6px 0 0;
    border-radius: 30px;
    background: rgba(255,255,255,.14);
    border: 1px solid rgba(255,255,255,.26);
    color: white;
    font-size: 12px;
    font-weight: 600;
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
    margin-bottom: 20px;
}

.kpi-card {
    background: white;
    padding: 20px 22px;
    border-radius: 20px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.06);
    min-height: 132px;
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
    margin-top: 8px;
}

.kpi-note {
    color: #94a3b8;
    font-size: 11px;
    margin-top: 4px;
}

.ds-card {
    background: white;
    border-radius: 20px;
    padding: 20px 22px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.05);
    min-height: 158px;
    border-top: 4px solid #2563eb;
}

.ds-card.purple { border-top-color: #7c3aed; }
.ds-card.cyan   { border-top-color: #0891b2; }
.ds-card.green  { border-top-color: #16a34a; }
.ds-card.amber  { border-top-color: #d97706; }
.ds-card.rose   { border-top-color: #e11d48; }

.ds-title {
    font-family: Manrope;
    font-size: 16px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 4px;
}

.ds-file {
    font-size: 11px;
    color: #2563eb;
    font-weight: 700;
    margin-bottom: 8px;
}

.ds-meta {
    font-size: 12.5px;
    color: #64748b;
    line-height: 1.6;
}

.badge-ok {
    display: inline-block;
    background: #dcfce7;
    color: #15803d;
    font-size: 11px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 20px;
    margin-top: 10px;
}

.badge-miss {
    display: inline-block;
    background: #fee2e2;
    color: #b91c1c;
    font-size: 11px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 20px;
    margin-top: 10px;
}

.why-box {
    background: linear-gradient(110deg, #e8f2ff, #f0eaff);
    border: 1px solid #dce8ff;
    padding: 20px 24px;
    border-radius: 20px;
    margin-bottom: 18px;
}

.why-box b {
    color: #172554;
}

.why-box p {
    color: #475569;
    font-size: 14px;
    line-height: 1.7;
    margin: 4px 0 0 0;
}

.footer {
    text-align: center;
    padding: 30px;
    color: #94a3b8;
    font-size: 11px;
    line-height: 1.8;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. SIDEBAR
# ============================================================

st.sidebar.markdown("""
# 📊 ECONOMIC OUTLOOK

### Data Explorer

Browse, filter, inspect, and download all macroeconomic datasets powering the US Recession Probability Tracker.

---
""")

st.sidebar.markdown("### 📁 DATA MANAGEMENT")
st.sidebar.caption(
    "Letakkan keenam file CSV di folder yang sama dengan aplikasi "
    "atau upload melalui menu berikut."
)

uploaded_files = st.sidebar.file_uploader(
    "Upload CSV datasets",
    type=["csv"],
    accept_multiple_files=True
)

# ============================================================
# 4. DATASET CATALOG & LOADING
# ============================================================

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

DATASET_CATALOG = {
    "recession_probability": {
        "title": "Recession Probability",
        "icon": "📉",
        "accent": "",
        "files": ["recession_probability.csv", "recession_probability_2.csv"],
        "freq": "Monthly",
        "desc": "Composite dataset combining Treasury spreads, labor market, inflation, credit spreads, GDP growth, sub-scores, and estimated recession probability with risk_tier."
    },
    "yield_curve": {
        "title": "Yield Curve",
        "icon": "📐",
        "accent": "cyan",
        "files": ["yield_curve.csv", "yield_curve_2.csv"],
        "freq": "Monthly",
        "desc": "US Treasury yields across maturities (3M, 1Y, 2Y, 5Y, 10Y, 30Y), T10Y2Y and T10Y3M spreads, plus inversion flags."
    },
    "credit_spreads": {
        "title": "Credit Spreads",
        "icon": "💳",
        "accent": "purple",
        "files": ["credit_spreads.csv", "credit_spreads_2.csv"],
        "freq": "Monthly",
        "desc": "Corporate bond yield spreads (BAA–10Y, AAA–10Y, BAA–AAA) and option-adjusted spreads (HY OAS, IG OAS) capturing credit stress."
    },
    "gdp_growth": {
        "title": "GDP Growth",
        "icon": "📊",
        "accent": "green",
        "files": ["gdp_growth.csv", "gdp_growth_2.csv"],
        "freq": "Quarterly",
        "desc": "Quarterly annualized GDP growth, real and nominal GDP levels, GDI, 2-quarter average growth, YoY growth, and technical recession flag."
    },
    "macro_indicators": {
        "title": "Macro Indicators",
        "icon": "🏭",
        "accent": "amber",
        "files": ["macro_indicators.csv", "macro_indicators_2.csv"],
        "freq": "Monthly",
        "desc": "Core US macroeconomic indicators including unemployment, Sahm Rule, jobless claims, CPI/PCE inflation, retail sales, M2 money supply, and sentiment."
    },
    "macro_news_sentiment": {
        "title": "Macro News Sentiment",
        "icon": "📰",
        "accent": "rose",
        "files": ["macro_news_sentiment.csv", "macro_news_sentiment_2.csv"],
        "freq": "Article-level",
        "desc": "Economic news headlines with publication dates, sources, URLs, sentiment scores, categories, recession-risk tags, and recovery signals."
    }
}

COLUMN_GLOSSARY = {
    "date": "Observation date",
    "recession_probability": "Estimated recession probability (%)",
    "risk_tier": "Qualitative risk level (low/moderate/elevated/high)",
    "t10y2y": "10Y minus 2Y Treasury yield spread (pp)",
    "t10y3m": "10Y minus 3M Treasury yield spread (pp)",
    "t10y2y_inverted": "1 if 10Y–2Y spread < 0, else 0",
    "t10y3m_inverted": "1 if 10Y–3M spread < 0, else 0",
    "gs10": "10-Year US Treasury constant maturity yield (%)",
    "gs2": "2-Year US Treasury constant maturity yield (%)",
    "gs3m": "3-Month US Treasury yield (%)",
    "unemployment_rate": "US unemployment rate (%)",
    "sahm_rule_indicator": "Sahm Rule recession indicator (pp)",
    "sahm_triggered": "1 if Sahm Rule threshold triggered",
    "initial_claims": "Initial jobless claims",
    "cpi_yoy_pct": "Headline CPI inflation YoY (%)",
    "core_cpi_yoy_pct": "Core CPI inflation YoY (%)",
    "core_pce_yoy_pct": "Core PCE inflation YoY (%)",
    "m2_yoy_pct": "M2 money supply growth YoY (%)",
    "consumer_sentiment": "Consumer sentiment index",
    "baa_10y_spread": "Moody's BAA minus 10Y Treasury spread (pp)",
    "aaa_10y_spread": "Moody's AAA minus 10Y Treasury spread (pp)",
    "baa_aaa_spread": "BAA minus AAA corporate spread (pp)",
    "hy_oas": "High-yield corporate bond OAS (%)",
    "ig_oas": "Investment-grade corporate bond OAS (%)",
    "gdp_growth_qoq_ann": "Quarterly annualized real GDP growth (%)",
    "gdp_growth_2q_avg": "2-quarter average GDP growth (%)",
    "gdp_real_yoy_pct": "Real GDP growth YoY (%)",
    "technical_recession": "1 if two consecutive negative GDP quarters",
    "nber_recession": "Official NBER recession flag",
    "sentiment": "Numeric sentiment polarity score",
    "sentiment_cat": "Sentiment category (positive/neutral/negative)",
    "is_recession_risk": "Boolean flag for recession-risk headline",
    "is_recovery_signal": "Boolean flag for recovery-signal headline"
}

uploaded_dict = {f.name: f for f in uploaded_files} if uploaded_files else {}

@st.cache_data
def read_csv_bytes(file_bytes):
    return pd.read_csv(BytesIO(file_bytes))

def load_dataset(candidate_names):
    for name in candidate_names:
        if name in uploaded_dict:
            return read_csv_bytes(uploaded_dict[name].getvalue()), name
    for name in candidate_names:
        for path in [
            BASE_DIR / name,
            BASE_DIR / "data" / name,
            Path.cwd() / name,
            Path.cwd() / "data" / name
        ]:
            if path.exists():
                return pd.read_csv(path), name
    return None, candidate_names[0]

def prepare_df(df):
    if df is None:
        return None
    df = df.copy()
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.sort_values("date").reset_index(drop=True)
    return df

loaded = {}
for key, meta in DATASET_CATALOG.items():
    raw_df, used_name = load_dataset(meta["files"])
    loaded[key] = {
        "df": prepare_df(raw_df),
        "filename": used_name,
        "meta": meta
    }

connected_count = sum(1 for v in loaded.values() if v["df"] is not None)
total_rows_all = sum(len(v["df"]) for v in loaded.values() if v["df"] is not None)

# ============================================================
# 5. HERO SECTION
# ============================================================

st.markdown(f"""
<div class="hero">
<div class="hero-label">DATA EXPLORER &nbsp; | &nbsp; US RECESSION PROBABILITY TRACKER</div>
<h1>Explore Every Dataset<br>Behind the Signals</h1>
<p>Inspect, filter, visualize, and download all six macroeconomic and sentiment datasets powering our analysis. Designed for clarity, transparency, and effortless exploration.</p>
<span class="hero-pill">🗂️ {connected_count} / {len(DATASET_CATALOG)} Datasets Connected</span>
<span class="hero-pill">📊 {total_rows_all:,} Total Records</span>
<span class="hero-pill">⬇️ Ready to Export CSV</span>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 6. DATASET OVERVIEW CARDS
# ============================================================

st.markdown("""
<div class="section-label">DATASET LIBRARY</div>
<div class="section-title">Six Core Datasets at a Glance</div>
<div class="section-description">Quick overview of file availability, size, frequency, and covered time periods.</div>
""", unsafe_allow_html=True)

card_cols = st.columns(3)
for i, (key, item) in enumerate(loaded.items()):
    meta = item["meta"]
    df = item["df"]
    with card_cols[i % 3]:
        if df is not None:
            if "date" in df.columns and df["date"].notna().any():
                period = f"{df['date'].min():%b %Y} – {df['date'].max():%b %Y}"
            else:
                period = "N/A"
            badge = '<span class="badge-ok">● Available</span>'
            stats_line = f"{len(df):,} rows &nbsp;•&nbsp; {len(df.columns)} columns &nbsp;•&nbsp; {meta['freq']}<br>Period: <b>{period}</b>"
        else:
            badge = '<span class="badge-miss">● Not Found</span>'
            stats_line = f"Frequency: {meta['freq']}<br>Please place file in app folder or upload."

        st.markdown(f"""
<div class="ds-card {meta['accent']}">
<div class="ds-title">{meta['icon']} {meta['title']}</div>
<div class="ds-file">{item['filename']}</div>
<div class="ds-meta">{stats_line}</div>
{badge}
</div>
""", unsafe_allow_html=True)
    if i % 3 == 2:
        st.write("")

# ============================================================
# 7. INTERACTIVE DATASET SELECTOR & DOWNLOAD
# ============================================================

st.write("")
st.markdown("""
<div class="section-label">INTERACTIVE EXPLORER</div>
<div class="section-title">Dive Into a Dataset</div>
<div class="section-description">Select any dataset below to filter by date, search records, inspect trends, and check data completeness.</div>
""", unsafe_allow_html=True)

keys = list(DATASET_CATALOG.keys())
labels = [f"{DATASET_CATALOG[k]['icon']} {DATASET_CATALOG[k]['title']}" for k in keys]
label_to_key = dict(zip(labels, keys))

sel_c1, sel_c2 = st.columns([2.2, 1])
with sel_c1:
    chosen_label = st.selectbox("Choose a dataset to explore:", labels, index=0)
    chosen_key = label_to_key[chosen_label]
    chosen_item = loaded[chosen_key]
    df_active = chosen_item["df"]
    meta_active = chosen_item["meta"]

with sel_c2:
    if df_active is not None:
        st.write("")
        st.download_button(
            label=f"⬇️ Download {chosen_item['filename']}",
            data=df_active.to_csv(index=False).encode("utf-8"),
            file_name=chosen_item["filename"],
            mime="text/csv",
            use_container_width=True
        )

st.markdown(f"""
<div class="why-box">
<b>{meta_active['icon']} About {meta_active['title']} ({chosen_item['filename']})</b>
<p>{meta_active['desc']}</p>
</div>
""", unsafe_allow_html=True)

if df_active is None:
    st.warning(f"Dataset `{chosen_item['filename']}` belum ditemukan. Upload melalui sidebar atau simpan di folder proyek.")
    st.stop()

# ============================================================
# 8. DATE FILTER & SEARCH
# ============================================================

df_filtered = df_active.copy()
has_date = "date" in df_filtered.columns and df_filtered["date"].notna().any()

f_col1, f_col2 = st.columns([2, 1.2])
with f_col1:
    if has_date:
        min_d = df_filtered["date"].min().date()
        max_d = df_filtered["date"].max().date()
        date_range = st.slider(
            "🗓️ Filter date range:",
            min_value=min_d,
            max_value=max_d,
            value=(min_d, max_d),
            format="YYYY-MM-DD"
        )
        df_filtered = df_filtered[
            (df_filtered["date"].dt.date >= date_range[0]) &
            (df_filtered["date"].dt.date <= date_range[1])
        ].reset_index(drop=True)

with f_col2:
    search_q = st.text_input(
        "🔍 Quick text search (optional):",
        placeholder="e.g. inflation, Reuters, high..."
    )
    if search_q.strip():
        mask = df_filtered.astype(str).apply(
            lambda col: col.str.contains(search_q.strip(), case=False, na=False)
        ).any(axis=1)
        df_filtered = df_filtered[mask].reset_index(drop=True)

# ============================================================
# 9. QUALITY KPI CARDS FOR ACTIVE DATASET
# ============================================================

total_rows = len(df_filtered)
total_cols = len(df_filtered.columns)
num_cols = df_filtered.select_dtypes(include="number").columns.tolist()
missing_total = int(df_filtered.isna().sum().sum())
total_cells = total_rows * total_cols
completeness = ((total_cells - missing_total) / total_cells * 100) if total_cells > 0 else 0.0

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">FILTERED ROWS</div>
<div class="kpi-value" style="color:#2563eb">{total_rows:,}</div>
<div class="kpi-note">Out of {len(df_active):,} total rows</div>
</div>
""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">TOTAL COLUMNS</div>
<div class="kpi-value" style="color:#7c3aed">{total_cols}</div>
<div class="kpi-note">{len(num_cols)} numeric columns</div>
</div>
""", unsafe_allow_html=True)

with k3:
    comp_color = "#16a34a" if completeness >= 95 else ("#d97706" if completeness >= 80 else "#dc2626")
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">COMPLETENESS</div>
<div class="kpi-value" style="color:{comp_color}">{completeness:.1f}%</div>
<div class="kpi-note">Non-missing cell ratio</div>
</div>
""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">MISSING VALUES</div>
<div class="kpi-value" style="color:#0891b2">{missing_total:,}</div>
<div class="kpi-note">Across all columns</div>
</div>
""", unsafe_allow_html=True)

st.write("")

# ============================================================
# 10. EXPLORATION TABS
# ============================================================

tab_table, tab_chart, tab_stats, tab_health = st.tabs([
    "📄 Interactive Table",
    "📈 Visual Preview",
    "📊 Summary Statistics",
    "🩺 Data Health & Dictionary"
])

with tab_table:
    t_c1, t_c2 = st.columns([1.2, 2])
    with t_c1:
        view_mode = st.radio(
            "Show rows:",
            ["Latest 25 rows", "Oldest 25 rows", "All filtered rows"],
            horizontal=True
        )
    with t_c2:
        selected_cols = st.multiselect(
            "Select columns to display:",
            options=list(df_filtered.columns),
            default=list(df_filtered.columns[:10])
        )

    display_df = df_filtered[selected_cols] if selected_cols else df_filtered
    if view_mode == "Latest 25 rows":
        st.dataframe(display_df.tail(25), use_container_width=True, hide_index=True)
    elif view_mode == "Oldest 25 rows":
        st.dataframe(display_df.head(25), use_container_width=True, hide_index=True)
    else:
        st.dataframe(display_df, use_container_width=True, hide_index=True)

with tab_chart:
    if chosen_key == "macro_news_sentiment" and "sentiment_cat" in df_filtered.columns:
        v1, v2 = st.columns(2)
        with v1:
            cat_counts = (
                df_filtered["sentiment_cat"]
                .fillna("Unknown").astype(str).str.title()
                .value_counts().reset_index()
            )
            cat_counts.columns = ["Sentiment", "Count"]
            fig_pie = px.pie(
                cat_counts, names="Sentiment", values="Count", hole=0.58,
                title="<b>News Sentiment Breakdown</b>",
                color_discrete_sequence=["#2563eb", "#8b5cf6", "#06b6d4", "#f59e0b", "#94a3b8"]
            )
            fig_pie.update_layout(paper_bgcolor="white", font=dict(family="DM Sans"), height=360)
            st.plotly_chart(fig_pie, use_container_width=True)
        with v2:
            if "sentiment" in df_filtered.columns:
                fig_hist = px.histogram(
                    df_filtered, x="sentiment", nbins=30,
                    title="<b>Sentiment Score Distribution</b>",
                    color_discrete_sequence=["#7c3aed"],
                    template="plotly_white"
                )
                fig_hist.update_layout(paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"), height=360)
                st.plotly_chart(fig_hist, use_container_width=True)
    elif num_cols:
        pick_col = st.selectbox("Select numeric indicator to plot:", num_cols)
        p1, p2 = st.columns([3, 2])
        with p1:
            if has_date:
                fig_line = px.area(
                    df_filtered, x="date", y=pick_col,
                    title=f"<b>{pick_col} Over Time</b>",
                    color_discrete_sequence=["#2563eb"],
                    template="plotly_white"
                )
                fig_line.update_traces(line=dict(width=2.5), fillcolor="rgba(37,99,235,0.10)")
                fig_line.update_layout(
                    paper_bgcolor="white", plot_bgcolor="white",
                    font=dict(family="DM Sans"), height=370,
                    hovermode="x unified", margin=dict(l=15, r=15, t=50, b=15)
                )
                st.plotly_chart(fig_line, use_container_width=True)
            else:
                st.info("No valid date column available for a time-series chart.")
        with p2:
            fig_dist = px.histogram(
                df_filtered, x=pick_col, nbins=30,
                title=f"<b>Distribution of {pick_col}</b>",
                color_discrete_sequence=["#7c3aed"],
                template="plotly_white"
            )
            fig_dist.update_layout(
                paper_bgcolor="white", plot_bgcolor="white",
                font=dict(family="DM Sans"), height=370,
                margin=dict(l=15, r=15, t=50, b=15)
            )
            st.plotly_chart(fig_dist, use_container_width=True)
    else:
        st.info("This dataset has no numeric columns available for visualization.")

with tab_stats:
    if num_cols and not df_filtered.empty:
        desc = df_filtered[num_cols].describe().T
        desc.columns = ["Count", "Mean", "Std Dev", "Min", "25% (Q1)", "Median (Q2)", "75% (Q3)", "Max"]
        st.dataframe(desc.style.format("{:,.4f}"), use_container_width=True)
    else:
        st.info("No numeric summary statistics available for the current filter.")

with tab_health:
    health_rows = []
    for col in df_filtered.columns:
        miss = int(df_filtered[col].isna().sum())
        pct = (miss / len(df_filtered) * 100) if len(df_filtered) > 0 else 0.0
        health_rows.append({
            "Column": col,
            "Type": str(df_filtered[col].dtype),
            "Missing": miss,
            "Missing (%)": round(pct, 2),
            "Status": "✅ Clean" if miss == 0 else ("⚠️ Partial" if pct < 30 else "🔴 High Missing"),
            "Description": COLUMN_GLOSSARY.get(col, "—")
        })
    health_df = pd.DataFrame(health_rows)
    st.dataframe(health_df, use_container_width=True, hide_index=True)

    missing_only = health_df[health_df["Missing"] > 0].sort_values("Missing (%)", ascending=True)
    if not missing_only.empty:
        fig_miss = px.bar(
            missing_only, x="Missing (%)", y="Column", orientation="h",
            title="<b>Columns with Missing Values (%)</b>",
            color="Missing (%)", color_continuous_scale="Blues",
            template="plotly_white"
        )
        fig_miss.update_layout(
            paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="DM Sans"), height=max(260, len(missing_only) * 26)
        )
        st.plotly_chart(fig_miss, use_container_width=True)

# ============================================================
# 11. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
<b>US RECESSION PROBABILITY TRACKER</b><br>
Data Explorer — Transparent & Interactive Macroeconomic Datasets<br><br>
Historical Economic Analysis | 2000 – Present<br>
Developed with Python, Streamlit, Pandas & Plotly
</div>
""", unsafe_allow_html=True)