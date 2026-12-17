"""
IPL Pressure Analytics Dashboard
Pressure-Reliable Player Identification (2022–2026)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────── PAGE CONFIG ────────────────────────────
st.set_page_config(
    page_title="IPL Pressure Analytics",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────── CUSTOM CSS ─────────────────────────────
st.markdown("""
<style>
:root {
    color-scheme: dark;
    --navy: #07111F;
    --panel: #0C1B2D;
    --panel-raised: #10243A;
    --line: rgba(136, 177, 214, 0.16);
    --text: #E8F1FA;
    --muted: #91A8BE;
    --blue: #39A9FF;
    --cyan: #38D9E8;
}
html, body, [class*="css"] {
    font-family: Inter, "Segoe UI", sans-serif;
}
.stApp {
    color: var(--text);
    background:
        radial-gradient(ellipse at 82% 0%, rgba(35, 122, 191, 0.16), transparent 34rem),
        linear-gradient(145deg, #07111F 0%, #081525 56%, #091827 100%);
}
header[data-testid="stHeader"] {
    background: rgba(7, 17, 31, 0.96);
}
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
[data-testid="stSidebar"] {
    width: 17rem !important;
    min-width: 17rem !important;
    background: linear-gradient(180deg, #091727 0%, #081321 100%);
    border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.2rem;
}
[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: var(--muted);
    font-weight: 700;
    letter-spacing: 0.04em;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] {
    gap: 0.35rem;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] label {
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 0.52rem 0.7rem;
    transition: background 160ms ease, border-color 160ms ease, color 160ms ease;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [data-testid="stMarkdownContainer"] p {
    color: #B5C9DC !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] label:hover {
    background: rgba(56, 217, 232, 0.08);
    border-color: var(--line);
    color: var(--text);
}
.hero-header {
    position: relative;
    overflow: hidden;
    padding: 1.5rem 1.65rem 1.4rem;
    margin: 0.2rem 0 1.7rem;
    border: 1px solid var(--line);
    border-radius: 18px;
    background: linear-gradient(110deg, rgba(16, 36, 58, 0.94), rgba(9, 24, 40, 0.72));
    box-shadow: 0 16px 42px rgba(0, 0, 0, 0.18);
}
.hero-header::after {
    position: absolute;
    top: -5rem;
    right: -2rem;
    width: 20rem;
    height: 15rem;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(57, 169, 255, 0.16), transparent 68%);
    content: "";
    pointer-events: none;
}
.hero-title {
    position: relative;
    z-index: 1;
    color: var(--text);
    font-size: clamp(1.75rem, 3vw, 2.55rem);
    font-weight: 800;
    letter-spacing: -0.035em;
    line-height: 1.15;
}
.hero-subtitle {
    position: relative;
    z-index: 1;
    margin-top: 0.55rem;
    color: var(--muted);
    font-size: 0.98rem;
    letter-spacing: 0.015em;
}
.section-title {
    margin: 1.65rem 0 0.9rem;
    padding-left: 0.8rem;
    border-left: 3px solid var(--cyan);
    color: var(--text);
    font-size: 1.16rem;
    font-weight: 750;
    letter-spacing: -0.015em;
}
.kpi-card {
    min-height: 142px;
    padding: 1.15rem 1rem;
    border: 1px solid rgba(133, 179, 218, 0.17);
    border-radius: 15px;
    background: linear-gradient(145deg, rgba(17, 40, 64, 0.88), rgba(10, 25, 42, 0.94));
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.16), inset 0 1px rgba(255, 255, 255, 0.035);
    text-align: center;
    transition: transform 180ms ease, border-color 180ms ease, box-shadow 180ms ease;
    backdrop-filter: blur(12px);
}
.kpi-card:hover {
    transform: translateY(-3px);
    border-color: rgba(56, 217, 232, 0.42);
    box-shadow: 0 16px 34px rgba(0, 0, 0, 0.24), 0 0 24px rgba(56, 217, 232, 0.08);
}
.kpi-icon { margin-bottom: 0.35rem; font-size: 1.45rem; }
.kpi-value {
    color: var(--cyan);
    font-size: 1.8rem;
    font-weight: 800;
    line-height: 1.15;
    font-variant-numeric: tabular-nums;
}
.kpi-label {
    margin-top: 0.45rem;
    color: var(--muted);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.075em;
    text-transform: uppercase;
}
.kpi-sub {
    margin-top: 0.38rem;
    color: #B5C9DC;
    font-size: 0.79rem;
    font-weight: 550;
}
.info-box {
    margin: 0.75rem 0;
    padding: 1.2rem 1.4rem;
    border: 1px solid var(--line);
    border-radius: 14px;
    background: linear-gradient(145deg, rgba(15, 35, 56, 0.92), rgba(9, 24, 40, 0.88));
    color: #C6D5E4;
    line-height: 1.75;
}
.info-box h4 { margin-bottom: 0.5rem; color: var(--cyan); }
.stDataFrame, [data-testid="stDataFrame"] {
    overflow: hidden;
    border: 1px solid var(--line);
    border-radius: 12px;
    background: rgba(10, 25, 42, 0.72);
}
[data-testid="metric-container"] {
    padding: 1rem;
    border: 1px solid var(--line);
    border-radius: 13px;
    background: linear-gradient(145deg, rgba(17, 40, 64, 0.88), rgba(10, 25, 42, 0.94));
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: var(--cyan) !important;
    font-weight: 800;
}
[data-testid="metric-container"] [data-testid="stMetricLabel"] { color: var(--muted) !important; }
[data-testid="stAlert"] {
    border: 1px solid var(--line);
    border-radius: 12px;
    background: rgba(15, 35, 56, 0.78);
}
[data-testid="stSelectbox"] label,
[data-testid="stMultiSelect"] label,
[data-testid="stRadio"] label {
    color: #B5C9DC;
    font-weight: 600;
}
[data-baseweb="select"] > div {
    border-color: var(--line);
    border-radius: 10px;
    background: rgba(12, 27, 45, 0.9);
}
.js-plotly-plot .plotly { background: transparent !important; }
input[type="radio"] { accent-color: var(--cyan); }
hr { border-color: var(--line); }
@media (max-width: 700px) {
    .main .block-container { padding: 1.1rem 1rem 2rem; }
    .hero-header { padding: 1.2rem 1.1rem; border-radius: 14px; }
    .kpi-card { min-height: 125px; padding: 0.95rem 0.75rem; }
    .section-title { margin-top: 1.35rem; font-size: 1.05rem; }
    [data-testid="stSidebar"] { width: min(86vw, 17rem) !important; min-width: min(86vw, 17rem) !important; }
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────── PLOTLY TEMPLATE ────────────────────────
PLOT_BG   = "rgba(7,17,31,0.0)"
PAPER_BG  = "rgba(7,17,31,0.0)"
GRID_COL  = "#20334A"
TEXT_COL  = "#D5E4F2"
ACCENT    = "#39A9FF"
ACCENT2   = "#38D9E8"

def ipl_layout(fig, title="", height=420):
    fig.update_layout(
        title=dict(text=title, font=dict(color=ACCENT, size=16, family="Inter"), x=0.02),
        plot_bgcolor=PLOT_BG,
        paper_bgcolor=PAPER_BG,
        font=dict(color=TEXT_COL, family="Inter"),
        height=height,
        margin=dict(l=20, r=20, t=50, b=20),
        legend=dict(
            bgcolor="rgba(9,24,40,0.88)",
            bordercolor=GRID_COL,
            borderwidth=1,
        ),
        xaxis=dict(gridcolor=GRID_COL, zerolinecolor=GRID_COL),
        yaxis=dict(gridcolor=GRID_COL, zerolinecolor=GRID_COL),
    )
    return fig

# ─────────────────────────── DATA LOADER ────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(__file__), "ipl_dashboard_data")

@st.cache_data(show_spinner=False)
def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        st.error(f"❌ File not found: {path}")
        return pd.DataFrame()
    try:
        return pd.read_csv(path)
    except Exception as e:
        st.error(f"❌ Error reading {filename}: {e}")
        return pd.DataFrame()

@st.cache_data(show_spinner=False)
def load_all():
    return {
        "top_batters":    load_csv("top_10_batters.csv"),
        "top_bowlers":    load_csv("top_10_bowlers.csv"),
        "combined":       load_csv("combined_top20.csv"),
        "elig_batters":   load_csv("eligible_batters.csv"),
        "elig_bowlers":   load_csv("eligible_bowlers.csv"),
        "season":         load_csv("season_pressure.csv"),
        "distribution":   load_csv("pressure_distribution.csv"),
        "deliveries":     load_csv("pressure_deliveries.csv"),
    }

data = load_all()

# ─────────────────────────── SIDEBAR NAV ────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:1rem 0;">
      <div style="font-size:2.5rem;">🏏</div>
      <div style="color:#38D9E8;font-size:1.1rem;font-weight:800;letter-spacing:1px;">IPL PRESSURE</div>
      <div style="color:#91A8BE;font-size:0.75rem;margin-top:0.2rem;">ANALYTICS DASHBOARD</div>
    </div>
    <hr style="border-color:#20334A;margin:0.5rem 0 1rem;">
    """, unsafe_allow_html=True)

    page_icons = {
        "Overview": "dashboard",
        "Batting Analysis": "sports_cricket",
        "Bowling Analysis": "sports",
        "Pressure Analysis": "query_stats",
        "Methodology": "menu_book",
    }
    page = st.radio(
        "Navigate",
        list(page_icons),
        format_func=lambda label: f":material/{page_icons[label]}:  {label}",
        label_visibility="collapsed",
    )

    st.markdown("""
    <hr style="border-color:#20334A;margin:1rem 0;">
    <div style="color:#91A8BE;font-size:0.7rem;text-align:center;line-height:1.6;">
      <b style="color:#38D9E8;">Dataset Scope</b><br>
      IPL 2022–2026<br>
      Ball-by-ball pressure analysis<br>
      Reliability = Percentile score
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────
# PAGE 1 — OVERVIEW
# ─────────────────────────────────────────────────────────────────────
if page == "Overview":
    st.markdown("""
    <div class="hero-header">
      <div class="hero-title">🏏 IPL Pressure Analytics</div>
      <div class="hero-subtitle">Pressure-Reliable Player Identification · 2022–2026</div>
    </div>
    """, unsafe_allow_html=True)

    season_df      = data["season"]
    dist_df        = data["distribution"]
    top_bat        = data["top_batters"]
    top_bowl       = data["top_bowlers"]
    elig_bat       = data["elig_batters"]
    elig_bowl      = data["elig_bowlers"]
    deliveries_df  = data["deliveries"]

    # ── KPI Calculations ──────────────────────────────────────────
    total_deliveries  = int(season_df["total_deliveries"].sum()) if not season_df.empty else 0
    pressure_delivers = int(season_df["pressure_deliveries"].sum()) if not season_df.empty else 0
    pressure_pct      = round(pressure_delivers / total_deliveries * 100, 1) if total_deliveries else 0
    n_batters         = len(elig_bat) if not elig_bat.empty else 0
    n_bowlers         = len(elig_bowl) if not elig_bowl.empty else 0
    top_bat_name      = top_bat.iloc[0]["striker_name_pressure"] if not top_bat.empty else "N/A"
    top_bat_score     = round(top_bat.iloc[0]["reliability_score"], 1) if not top_bat.empty else 0
    top_bowl_name     = top_bowl.iloc[0]["bowler_name_pressure"] if not top_bowl.empty else "N/A"
    top_bowl_score    = round(top_bowl.iloc[0]["reliability_score"], 1) if not top_bowl.empty else 0
    total_matches     = int(season_df["matches"].sum()) if not season_df.empty else 0
    top_bat_details = (
        f"SR: {round(top_bat.iloc[0]['pressure_sr'], 1)} | "
        f"Avg: {round(top_bat.iloc[0]['pressure_average'], 1)} | "
        f"Runs: {int(top_bat.iloc[0]['pressure_runs'])}"
        if not top_bat.empty else "No eligible batter data available"
    )
    top_bowl_details = (
        f"Eco: {round(top_bowl.iloc[0]['pressure_economy'], 2)} | "
        f"Wkts: {int(top_bowl.iloc[0]['pressure_wickets'])} | "
        f"Avg: {round(top_bowl.iloc[0]['pressure_average'], 1)}"
        if not top_bowl.empty else "No eligible bowler data available"
    )

    # ── KPI Cards ─────────────────────────────────────────────────
    kpis = [
        ("🎯", f"{total_deliveries:,}", "Total Deliveries", ""),
        ("🔥", f"{pressure_pct}%", "Pressure Delivery %", f"{pressure_delivers:,} balls"),
        ("🏏", str(n_batters), "Eligible Batters", "Min. 10 pressure innings"),
        ("🎳", str(n_bowlers), "Eligible Bowlers", "Min. 10 pressure spells"),
        ("🏆", str(total_matches), "Total Matches", "2022–2026"),
    ]
    for start in range(0, len(kpis), 3):
        columns = st.columns(min(3, len(kpis) - start))
        for col, (icon, val, label, sub) in zip(columns, kpis[start:start + 3]):
            with col:
                st.markdown(f"""
                <div class="kpi-card">
                  <div class="kpi-icon">{icon}</div>
                  <div class="kpi-value">{val}</div>
                  <div class="kpi-label">{label}</div>
                  {'<div class="kpi-sub">' + sub + '</div>' if sub else ''}
                </div>
                """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Top Players ───────────────────────────────────────────────
    st.markdown('<div class="section-title">🏆 Top Pressure-Reliable Players</div>', unsafe_allow_html=True)
    col_bat, col_bowl = st.columns(2)

    with col_bat:
        st.markdown(f"""
        <div class="kpi-card" style="text-align:left;padding:1.5rem;">
          <div style="color:#91A8BE;font-size:0.75rem;font-weight:600;text-transform:uppercase;letter-spacing:1px;">
            🏏 Top Pressure Batter</div>
          <div style="font-size:1.6rem;font-weight:800;color:#38D9E8;margin:0.5rem 0;">{top_bat_name}</div>
          <div style="color:#B5C9DC;">Reliability Score: <b style="color:#38D9E8;">{top_bat_score}</b> / 100</div>
          <div style="color:#91A8BE;font-size:0.8rem;margin-top:0.3rem;">
            {top_bat_details}
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col_bowl:
        st.markdown(f"""
        <div class="kpi-card" style="text-align:left;padding:1.5rem;">
          <div style="color:#ff9966;font-size:0.75rem;font-weight:600;text-transform:uppercase;letter-spacing:1px;">
            🎳 Top Pressure Bowler</div>
          <div style="font-size:1.6rem;font-weight:800;color:#38D9E8;margin:0.5rem 0;">{top_bowl_name}</div>
          <div style="color:#B5C9DC;">Reliability Score: <b style="color:#38D9E8;">{top_bowl_score}</b> / 100</div>
          <div style="color:#91A8BE;font-size:0.8rem;margin-top:0.3rem;">
            {top_bowl_details}
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Season Pressure Trend ─────────────────────────────────────
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown('<div class="section-title">📈 Season-wise Pressure Trend</div>', unsafe_allow_html=True)
        if not season_df.empty:
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=season_df["season"].astype(str),
                y=season_df["normal_deliveries"],
                name="Normal Deliveries",
                marker_color="#193C58",
                hovertemplate="Season: %{x}<br>Normal: %{y:,}<extra></extra>",
            ))
            fig.add_trace(go.Bar(
                x=season_df["season"].astype(str),
                y=season_df["pressure_deliveries"],
                name="Pressure Deliveries",
                marker_color=ACCENT,
                hovertemplate="Season: %{x}<br>Pressure: %{y:,}<extra></extra>",
            ))
            fig.add_trace(go.Scatter(
                x=season_df["season"].astype(str),
                y=season_df["pressure_percentage"],
                name="Pressure %",
                yaxis="y2",
                line=dict(color="#38D9E8", width=3),
                mode="lines+markers",
                marker=dict(size=8, color="#38D9E8"),
                hovertemplate="Season: %{x}<br>Pressure %%: %{y:.1f}%%<extra></extra>",
            ))
            fig.update_layout(
                barmode="stack",
                yaxis2=dict(
                    overlaying="y", side="right",
                    title="Pressure %", range=[0, 60],
                    gridcolor=GRID_COL, tickfont=dict(color="#38D9E8"),
                ),
                xaxis_title="Season",
                yaxis_title="Deliveries",
            )
            ipl_layout(fig, height=380)
            st.plotly_chart(fig, width="stretch")
        else:
            st.info("Season-wise delivery data is not available.")

    with col_right:
        st.markdown('<div class="section-title">🍩 Pressure Distribution</div>', unsafe_allow_html=True)
        if not dist_df.empty:
            colors = ["#193C58", ACCENT, "#38D9E8"]
            fig = go.Figure(go.Pie(
                labels=dist_df["pressure_type"],
                values=dist_df["deliveries"],
                hole=0.55,
                marker=dict(colors=colors, line=dict(color="#07111F", width=2)),
                textinfo="label+percent",
                textfont=dict(color="#fff", size=11),
                hovertemplate="%{label}<br>Deliveries: %{value:,}<br>%{percent}<extra></extra>",
            ))
            fig.add_annotation(
                text="<b>Delivery<br>Split</b>",
                x=0.5, y=0.5, showarrow=False,
                font=dict(color=ACCENT, size=14),
            )
            ipl_layout(fig, height=380)
            st.plotly_chart(fig, width="stretch")
        else:
            st.info("Pressure distribution data is not available.")

    # ── Season table ──────────────────────────────────────────────
    if not season_df.empty:
        st.markdown('<div class="section-title">📋 Season Summary</div>', unsafe_allow_html=True)
        display_season = season_df.copy()
        display_season["pressure_percentage"] = display_season["pressure_percentage"].round(2)
        display_season.columns = ["Season","Total Deliveries","Pressure Deliveries","Matches","Normal Deliveries","Pressure %"]
        st.dataframe(
            display_season.set_index("Season"),
            width="stretch",
        )
    else:
        st.info("Season summary is not available in the loaded dataset.")

# ─────────────────────────────────────────────────────────────────────
# PAGE 2 — BATTING ANALYSIS
# ─────────────────────────────────────────────────────────────────────
elif page == "Batting Analysis":
    st.markdown("""
    <div class="hero-header">
      <div class="hero-title">🏏 Batting Under Pressure</div>
      <div class="hero-subtitle">Top 10 Pressure-Reliable Batters · 2022–2026</div>
    </div>
    """, unsafe_allow_html=True)

    top_bat   = data["top_batters"]
    elig_bat  = data["elig_batters"]

    if top_bat.empty:
        st.warning("No batter data available.")
        st.stop()

    # ── Leaderboard ───────────────────────────────────────────────
    st.markdown('<div class="section-title">🏆 Reliability Score Leaderboard</div>', unsafe_allow_html=True)

    fig = go.Figure(go.Bar(
        x=top_bat["reliability_score"],
        y=top_bat["striker_name_pressure"],
        orientation="h",
        marker=dict(
            color=top_bat["reliability_score"],
            colorscale=[[0, "#20334A"], [0.5, "#39A9FF"], [1.0, "#38D9E8"]],
            showscale=True,
            colorbar=dict(title="Score", tickfont=dict(color=TEXT_COL)),
        ),
        text=top_bat["reliability_score"].round(1),
        textposition="outside",
        textfont=dict(color=TEXT_COL, size=12),
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Reliability Score: %{x:.1f}<br>"
            "<extra></extra>"
        ),
    ))
    fig.update_layout(yaxis=dict(autorange="reversed"))
    ipl_layout(fig, "Top 10 Pressure-Reliable Batters", height=420)
    st.plotly_chart(fig, width="stretch")

    # ── Stats Table ───────────────────────────────────────────────
    st.markdown('<div class="section-title">📊 Detailed Pressure Statistics</div>', unsafe_allow_html=True)
    display_bat = top_bat.copy()
    display_bat["pressure_sr"]       = display_bat["pressure_sr"].round(1)
    display_bat["pressure_average"]  = display_bat["pressure_average"].round(1)
    display_bat["pressure_dot_pct"]  = display_bat["pressure_dot_pct"].round(1)
    display_bat["reliability_score"] = display_bat["reliability_score"].round(1)
    display_bat = display_bat.rename(columns={
        "rank": "Rank",
        "striker_name_pressure": "Player",
        "pressure_runs": "Runs",
        "pressure_balls": "Balls",
        "pressure_matches": "Matches",
        "pressure_sr": "Strike Rate",
        "pressure_average": "Average",
        "pressure_dot_pct": "Dot Ball %",
        "reliability_score": "Reliability Score",
    })
    st.dataframe(display_bat.set_index("Rank"), width="stretch")

    # ── Multi-metric radar ─────────────────────────────────────────
    st.markdown('<div class="section-title">🎯 Multi-Metric Comparison</div>', unsafe_allow_html=True)
    col_left, col_right = st.columns(2)

    with col_left:
        # Strike Rate vs Average scatter
        fig = px.scatter(
            top_bat,
            x="pressure_sr", y="pressure_average",
            size="pressure_runs",
            color="reliability_score",
            text="striker_name_pressure",
            color_continuous_scale=["#20334A", "#39A9FF", "#38D9E8"],
            labels={
                "pressure_sr": "Strike Rate",
                "pressure_average": "Batting Average",
                "reliability_score": "Reliability",
                "pressure_runs": "Runs",
            },
            title="Strike Rate vs Average (bubble = Runs)",
        )
        fig.update_traces(textposition="top center", textfont=dict(size=9, color=TEXT_COL))
        ipl_layout(fig, "Strike Rate vs Average", height=420)
        st.plotly_chart(fig, width="stretch")

    with col_right:
        # Runs & Dot Ball %
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Bar(
            x=top_bat["striker_name_pressure"],
            y=top_bat["pressure_runs"],
            name="Pressure Runs",
            marker_color=ACCENT,
            hovertemplate="%{x}<br>Runs: %{y}<extra></extra>",
        ), secondary_y=False)
        fig.add_trace(go.Scatter(
            x=top_bat["striker_name_pressure"],
            y=top_bat["pressure_dot_pct"],
            name="Dot Ball %",
            line=dict(color="#38D9E8", width=2),
            mode="lines+markers",
            marker=dict(size=7),
            hovertemplate="%{x}<br>Dot %%: %{y:.1f}%%<extra></extra>",
        ), secondary_y=True)
        fig.update_yaxes(title_text="Pressure Runs", secondary_y=False,
                         gridcolor=GRID_COL, zerolinecolor=GRID_COL)
        fig.update_yaxes(title_text="Dot Ball %", secondary_y=True,
                         gridcolor=GRID_COL)
        fig.update_xaxes(tickangle=-35, gridcolor=GRID_COL)
        ipl_layout(fig, "Runs & Dot Ball %", height=420)
        st.plotly_chart(fig, width="stretch")

    # ── Player Deep-Dive ──────────────────────────────────────────
    st.markdown('<div class="section-title">🔍 Player Deep-Dive: Pressure vs Normal</div>', unsafe_allow_html=True)

    if not elig_bat.empty:
        player_list = sorted(elig_bat["striker_name_pressure"].unique().tolist())
        default_players = top_bat["striker_name_pressure"].head(3).tolist()
        default_players = [p for p in default_players if p in player_list]

        selected_players = st.multiselect(
            "Select batters to compare",
            player_list,
            default=default_players,
            max_selections=5,
        )

        if selected_players:
            filtered = elig_bat[elig_bat["striker_name_pressure"].isin(selected_players)]

            # Pressure vs Normal SR comparison
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name="Normal SR",
                x=filtered["striker_name_pressure"],
                y=filtered["normal_sr"].round(1),
                marker_color="#193C58",
                hovertemplate="%{x}<br>Normal SR: %{y}<extra></extra>",
            ))
            fig.add_trace(go.Bar(
                name="Pressure SR",
                x=filtered["striker_name_pressure"],
                y=filtered["pressure_sr"].round(1),
                marker_color=ACCENT,
                hovertemplate="%{x}<br>Pressure SR: %{y}<extra></extra>",
            ))
            fig.update_layout(barmode="group")
            ipl_layout(fig, "Normal vs Pressure Strike Rate", height=380)
            st.plotly_chart(fig, width="stretch")

            # Average comparison
            fig2 = go.Figure()
            fig2.add_trace(go.Bar(
                name="Normal Average",
                x=filtered["striker_name_pressure"],
                y=filtered["normal_average"].round(1),
                marker_color="#193C58",
                hovertemplate="%{x}<br>Normal Avg: %{y}<extra></extra>",
            ))
            fig2.add_trace(go.Bar(
                name="Pressure Average",
                x=filtered["striker_name_pressure"],
                y=filtered["pressure_average"].round(1),
                marker_color=ACCENT,
                hovertemplate="%{x}<br>Pressure Avg: %{y}<extra></extra>",
            ))
            fig2.update_layout(barmode="group")
            ipl_layout(fig2, "Normal vs Pressure Batting Average", height=380)
            st.plotly_chart(fig2, width="stretch")

            # Detail table
            detail_cols = {
                "striker_name_pressure": "Player",
                "pressure_runs": "P-Runs", "pressure_balls": "P-Balls",
                "pressure_matches": "P-Matches", "pressure_sr": "P-SR",
                "pressure_average": "P-Avg", "pressure_dot_pct": "P-Dot%",
                "normal_sr": "N-SR", "normal_average": "N-Avg",
                "sr_change": "SR Change%", "reliability_score": "Reliability",
            }
            show = filtered[list(detail_cols.keys())].copy()
            for col in ["pressure_sr","pressure_average","pressure_dot_pct",
                        "normal_sr","normal_average","sr_change","reliability_score"]:
                if col in show.columns:
                    show[col] = show[col].round(1)
            show = show.rename(columns=detail_cols)
            st.dataframe(show.set_index("Player"), width="stretch")
        else:
            st.info("Select at least one batter above.")
    else:
        st.warning("Eligible batter data not available.")

# ─────────────────────────────────────────────────────────────────────
# PAGE 3 — BOWLING ANALYSIS
# ─────────────────────────────────────────────────────────────────────
elif page == "Bowling Analysis":
    st.markdown("""
    <div class="hero-header">
      <div class="hero-title">🎳 Bowling Under Pressure</div>
      <div class="hero-subtitle">Top 10 Pressure-Reliable Bowlers · 2022–2026</div>
    </div>
    """, unsafe_allow_html=True)

    top_bowl  = data["top_bowlers"]
    elig_bowl = data["elig_bowlers"]

    if top_bowl.empty:
        st.warning("No bowler data available.")
        st.stop()

    # ── Leaderboard ───────────────────────────────────────────────
    st.markdown('<div class="section-title">🏆 Reliability Score Leaderboard</div>', unsafe_allow_html=True)

    fig = go.Figure(go.Bar(
        x=top_bowl["reliability_score"],
        y=top_bowl["bowler_name_pressure"],
        orientation="h",
        marker=dict(
            color=top_bowl["reliability_score"],
            colorscale=[[0, "#0B5A80"], [0.5, "#1683B8"], [1.0, "#38D9E8"]],
            showscale=True,
            colorbar=dict(title="Score", tickfont=dict(color=TEXT_COL)),
        ),
        text=top_bowl["reliability_score"].round(1),
        textposition="outside",
        textfont=dict(color=TEXT_COL, size=12),
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Reliability Score: %{x:.1f}<br>"
            "<extra></extra>"
        ),
    ))
    fig.update_layout(yaxis=dict(autorange="reversed"))
    ipl_layout(fig, "Top 10 Pressure-Reliable Bowlers", height=420)
    st.plotly_chart(fig, width="stretch")

    # ── Stats Table ───────────────────────────────────────────────
    st.markdown('<div class="section-title">📊 Detailed Pressure Statistics</div>', unsafe_allow_html=True)
    display_bowl = top_bowl.copy()
    for c in ["pressure_economy","pressure_average","pressure_dot_pct","reliability_score"]:
        display_bowl[c] = display_bowl[c].round(2)
    display_bowl = display_bowl.rename(columns={
        "rank": "Rank",
        "bowler_name_pressure": "Player",
        "pressure_runs": "Runs Conceded",
        "pressure_balls": "Balls",
        "pressure_wickets": "Wickets",
        "pressure_matches": "Matches",
        "pressure_economy": "Economy",
        "pressure_average": "Average",
        "pressure_dot_pct": "Dot Ball %",
        "reliability_score": "Reliability Score",
    })
    st.dataframe(display_bowl.set_index("Rank"), width="stretch")

    # ── Multi-metric charts ───────────────────────────────────────
    st.markdown('<div class="section-title">🎯 Multi-Metric Comparison</div>', unsafe_allow_html=True)
    col_left, col_right = st.columns(2)

    with col_left:
        fig = px.scatter(
            top_bowl,
            x="pressure_economy", y="pressure_average",
            size="pressure_wickets",
            color="reliability_score",
            text="bowler_name_pressure",
            color_continuous_scale=["#0B5A80", "#1683B8", "#38D9E8"],
            labels={
                "pressure_economy": "Economy Rate",
                "pressure_average": "Bowling Average",
                "reliability_score": "Reliability",
                "pressure_wickets": "Wickets",
            },
        )
        fig.update_traces(textposition="top center", textfont=dict(size=9, color=TEXT_COL))
        ipl_layout(fig, "Economy vs Average (bubble = Wickets)", height=420)
        st.plotly_chart(fig, width="stretch")

    with col_right:
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Bar(
            x=top_bowl["bowler_name_pressure"],
            y=top_bowl["pressure_wickets"],
            name="Wickets",
            marker_color="#38D9E8",
            hovertemplate="%{x}<br>Wickets: %{y}<extra></extra>",
        ), secondary_y=False)
        fig.add_trace(go.Scatter(
            x=top_bowl["bowler_name_pressure"],
            y=top_bowl["pressure_dot_pct"],
            name="Dot Ball %",
            line=dict(color=ACCENT, width=2),
            mode="lines+markers",
            marker=dict(size=7),
            hovertemplate="%{x}<br>Dot %%: %{y:.1f}%%<extra></extra>",
        ), secondary_y=True)
        fig.update_yaxes(title_text="Wickets", secondary_y=False,
                         gridcolor=GRID_COL, zerolinecolor=GRID_COL)
        fig.update_yaxes(title_text="Dot Ball %", secondary_y=True, gridcolor=GRID_COL)
        fig.update_xaxes(tickangle=-35, gridcolor=GRID_COL)
        ipl_layout(fig, "Wickets & Dot Ball %", height=420)
        st.plotly_chart(fig, width="stretch")

    # ── Economy radar ─────────────────────────────────────────────
    st.markdown('<div class="section-title">🌐 Economy Rate Radar</div>', unsafe_allow_html=True)
    radar_cats = top_bowl["bowler_name_pressure"].tolist()
    fig_radar = go.Figure()
    # Invert economy (lower = better) for radar display
    max_eco = top_bowl["pressure_economy"].max()
    fig_radar.add_trace(go.Scatterpolar(
        r=(max_eco - top_bowl["pressure_economy"] + 1).tolist() + [(max_eco - top_bowl["pressure_economy"].iloc[0] + 1)],
        theta=radar_cats + [radar_cats[0]],
        fill="toself",
        name="Economy (inverted)",
        line=dict(color="#38D9E8"),
        fillcolor="rgba(56,217,232,0.2)",
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=(top_bowl["pressure_dot_pct"] / 10).tolist() + [top_bowl["pressure_dot_pct"].iloc[0] / 10],
        theta=radar_cats + [radar_cats[0]],
        fill="toself",
        name="Dot Ball % (÷10)",
        line=dict(color=ACCENT),
        fillcolor="rgba(56,217,232,0.15)",
    ))
    fig_radar.update_layout(
        polar=dict(
            bgcolor="rgba(7,17,31,0.5)",
            radialaxis=dict(visible=True, gridcolor=GRID_COL, tickfont=dict(color=TEXT_COL)),
            angularaxis=dict(tickfont=dict(color=TEXT_COL, size=10)),
        ),
        paper_bgcolor=PAPER_BG,
        plot_bgcolor=PLOT_BG,
        font=dict(color=TEXT_COL),
        height=450,
        margin=dict(l=50, r=50, t=50, b=50),
        legend=dict(bgcolor="rgba(7,17,31,0.8)", bordercolor=GRID_COL),
    )
    st.plotly_chart(fig_radar, width="stretch")

    # ── Player Deep-Dive ──────────────────────────────────────────
    st.markdown('<div class="section-title">🔍 Bowler Deep-Dive: Pressure vs Normal</div>', unsafe_allow_html=True)

    if not elig_bowl.empty:
        bowler_list = sorted(elig_bowl["bowler_name_pressure"].unique().tolist())
        default_bowlers = top_bowl["bowler_name_pressure"].head(3).tolist()
        default_bowlers = [b for b in default_bowlers if b in bowler_list]

        selected_bowlers = st.multiselect(
            "Select bowlers to compare",
            bowler_list,
            default=default_bowlers,
            max_selections=5,
        )

        if selected_bowlers:
            filtered = elig_bowl[elig_bowl["bowler_name_pressure"].isin(selected_bowlers)]

            col_a, col_b = st.columns(2)
            with col_a:
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    name="Normal Economy",
                    x=filtered["bowler_name_pressure"],
                    y=filtered["normal_economy"].round(2),
                    marker_color="#0B5A80",
                    hovertemplate="%{x}<br>Normal Eco: %{y}<extra></extra>",
                ))
                fig.add_trace(go.Bar(
                    name="Pressure Economy",
                    x=filtered["bowler_name_pressure"],
                    y=filtered["pressure_economy"].round(2),
                    marker_color="#38D9E8",
                    hovertemplate="%{x}<br>Pressure Eco: %{y}<extra></extra>",
                ))
                fig.update_layout(barmode="group")
                ipl_layout(fig, "Normal vs Pressure Economy", height=380)
                st.plotly_chart(fig, width="stretch")

            with col_b:
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    name="Normal Avg",
                    x=filtered["bowler_name_pressure"],
                    y=filtered["normal_average"].round(1),
                    marker_color="#0B5A80",
                    hovertemplate="%{x}<br>Normal Avg: %{y}<extra></extra>",
                ))
                fig.add_trace(go.Bar(
                    name="Pressure Avg",
                    x=filtered["bowler_name_pressure"],
                    y=filtered["pressure_average"].round(1),
                    marker_color="#38D9E8",
                    hovertemplate="%{x}<br>Pressure Avg: %{y}<extra></extra>",
                ))
                fig.update_layout(barmode="group")
                ipl_layout(fig, "Normal vs Pressure Bowling Average", height=380)
                st.plotly_chart(fig, width="stretch")

            detail_cols = {
                "bowler_name_pressure": "Player",
                "pressure_wickets": "P-Wickets", "pressure_balls": "P-Balls",
                "pressure_matches": "P-Matches", "pressure_economy": "P-Eco",
                "pressure_average": "P-Avg", "pressure_dot_pct": "P-Dot%",
                "normal_economy": "N-Eco", "normal_average": "N-Avg",
                "reliability_score": "Reliability",
            }
            show = filtered[list(detail_cols.keys())].copy()
            for col in ["pressure_economy","pressure_average","pressure_dot_pct",
                        "normal_economy","normal_average","reliability_score"]:
                if col in show.columns:
                    show[col] = show[col].round(2)
            show = show.rename(columns=detail_cols)
            st.dataframe(show.set_index("Player"), width="stretch")
        else:
            st.info("Select at least one bowler above.")
    else:
        st.warning("Eligible bowler data not available.")

# ─────────────────────────────────────────────────────────────────────
# PAGE 4 — PRESSURE ANALYSIS
# ─────────────────────────────────────────────────────────────────────
elif page == "Pressure Analysis":
    st.markdown("""
    <div class="hero-header">
      <div class="hero-title">📊 Pressure Analysis</div>
      <div class="hero-subtitle">Delivery-level pressure classification · 2022–2026</div>
    </div>
    """, unsafe_allow_html=True)

    dist_df    = data["distribution"]
    season_df  = data["season"]
    del_df     = data["deliveries"]

    # ── Distribution overview ─────────────────────────────────────
    st.markdown('<div class="section-title">📦 Delivery Distribution Overview</div>', unsafe_allow_html=True)

    if not dist_df.empty:
        c1, c2, c3 = st.columns(3)
        for i, row in dist_df.iterrows():
            col = [c1, c2, c3][i % 3]
            with col:
                colour = "#193C58" if row["pressure_type"] == "Normal" else \
                         (ACCENT if "First" in row["pressure_type"] else "#38D9E8")
                st.markdown(f"""
                <div class="kpi-card">
                  <div class="kpi-value" style="color:{colour};">{row['deliveries']:,}</div>
                  <div class="kpi-label">{row['pressure_type']}</div>
                  <div class="kpi-sub">{round(row['percentage'],1)}% of all deliveries</div>
                  <div style="color:#91A8BE;font-size:0.75rem;">{int(row['matches'])} matches</div>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.info("Delivery distribution data is not available.")

    st.markdown("<br>", unsafe_allow_html=True)

    col_l, col_r = st.columns(2)

    with col_l:
        st.markdown('<div class="section-title">🍩 Pressure Type Breakdown</div>', unsafe_allow_html=True)
        if not dist_df.empty:
            colors = ["#193C58", ACCENT, "#38D9E8"]
            fig = go.Figure(go.Pie(
                labels=dist_df["pressure_type"],
                values=dist_df["deliveries"],
                hole=0.5,
                marker=dict(colors=colors, line=dict(color="#07111F", width=2)),
                textinfo="label+percent",
                textfont=dict(color="#fff", size=11),
                hovertemplate="%{label}<br>%{value:,} deliveries<br>%{percent}<extra></extra>",
            ))
            ipl_layout(fig, height=380)
            st.plotly_chart(fig, width="stretch")
        else:
            st.info("Delivery distribution data is not available.")

    with col_r:
        st.markdown('<div class="section-title">📈 Season-wise Pressure %</div>', unsafe_allow_html=True)
        if not season_df.empty:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=season_df["season"].astype(str),
                y=season_df["pressure_percentage"].round(2),
                mode="lines+markers+text",
                line=dict(color=ACCENT, width=3),
                marker=dict(size=10, color=ACCENT, line=dict(color="#07111F", width=2)),
                text=season_df["pressure_percentage"].round(1).astype(str) + "%",
                textposition="top center",
                textfont=dict(color=TEXT_COL, size=11),
                fill="tozeroy",
                fillcolor="rgba(56,217,232,0.08)",
                hovertemplate="Season %{x}<br>Pressure %%: %{y:.2f}%%<extra></extra>",
            ))
            fig.update_layout(
                xaxis_title="Season",
                yaxis_title="Pressure Delivery %",
                yaxis=dict(range=[25, 42]),
            )
            ipl_layout(fig, height=380)
            st.plotly_chart(fig, width="stretch")
        else:
            st.info("Season-level pressure data is not available.")

    # ── Innings analysis from raw deliveries ──────────────────────
    if not del_df.empty:
        st.markdown('<div class="section-title">🏟️ Innings Pressure Breakdown</div>', unsafe_allow_html=True)

        # Filters
        sub_df = del_df.copy()
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            season_filter_col = "season" if "season" in del_df.columns else None
            if season_filter_col and del_df[season_filter_col].nunique() > 1:
                seasons = sorted(del_df[season_filter_col].unique().tolist())
                sel_seasons = st.multiselect(
                    "Filter by Season", seasons, default=seasons,
                    key="del_season"
                )
                sub_df = sub_df[sub_df[season_filter_col].isin(sel_seasons)]
        with col_f2:
            if "innings" in del_df.columns:
                innings_opts = sorted(del_df["innings"].unique().tolist())
                sel_innings = st.multiselect(
                    "Filter by Innings", innings_opts, default=innings_opts,
                    key="del_innings"
                )
                sub_df = sub_df[sub_df["innings"].isin(sel_innings)]

        if sub_df.empty:
            st.info("No deliveries match the selected filters. Update the filters to continue.")

        if not sub_df.empty and "innings" in sub_df.columns and "is_pressure" in sub_df.columns:
            innings_pressure = sub_df.groupby(["innings","is_pressure"]).size().reset_index(name="count")
            innings_pressure["is_pressure"] = innings_pressure["is_pressure"].astype(str)
            innings_pressure["innings_label"] = innings_pressure["innings"].map(
                {1: "1st Innings", 2: "2nd Innings"}
            ).fillna(innings_pressure["innings"].astype(str))

            fig = px.bar(
                innings_pressure,
                x="innings_label", y="count",
                color="is_pressure",
                barmode="group",
                color_discrete_map={"True": ACCENT, "False": "#193C58"},
                labels={"count": "Deliveries", "innings_label": "Innings", "is_pressure": "Is Pressure"},
                text_auto=True,
            )
            ipl_layout(fig, "Pressure vs Normal — by Innings", height=380)
            st.plotly_chart(fig, width="stretch")

        # Pressure type breakdown per innings
        if not sub_df.empty and "innings" in sub_df.columns and "pressure_type" in sub_df.columns:
            pt_innings = sub_df.groupby(["innings","pressure_type"]).size().reset_index(name="count")
            pt_innings["innings_label"] = pt_innings["innings"].map(
                {1: "1st Innings", 2: "2nd Innings"}
            ).fillna(pt_innings["innings"].astype(str))

            fig = px.bar(
                pt_innings,
                x="innings_label", y="count",
                color="pressure_type",
                barmode="stack",
                labels={"count": "Deliveries", "innings_label": "Innings", "pressure_type": "Pressure Type"},
                color_discrete_sequence=[ACCENT, "#38D9E8", "#193C58"],
                text_auto=True,
            )
            ipl_layout(fig, "Pressure Types per Innings", height=380)
            st.plotly_chart(fig, width="stretch")

        # Runs distribution
        if "runs" in sub_df.columns:
            st.markdown('<div class="section-title">📊 Runs Distribution: Pressure vs Normal</div>',
                        unsafe_allow_html=True)

            if "is_legal_ball" in sub_df.columns:
                legal = sub_df[sub_df["is_legal_ball"] == True]
            else:
                legal = sub_df

            pressure_runs   = legal[legal["is_pressure"] == True]["runs"]
            normal_runs     = legal[legal["is_pressure"] == False]["runs"]

            if len(pressure_runs) > 0 or len(normal_runs) > 0:
                fig = go.Figure()
                fig.add_trace(go.Histogram(
                    x=pressure_runs, name="Pressure", nbinsx=10,
                    marker_color=ACCENT, opacity=0.75,
                    hovertemplate="Runs: %{x}<br>Count: %{y}<extra>Pressure</extra>",
                ))
                fig.add_trace(go.Histogram(
                    x=normal_runs, name="Normal", nbinsx=10,
                    marker_color="#193C58", opacity=0.75,
                    hovertemplate="Runs: %{x}<br>Count: %{y}<extra>Normal</extra>",
                ))
                fig.update_layout(barmode="overlay")
                ipl_layout(fig, "Runs per Ball Distribution", height=380)
                st.plotly_chart(fig, width="stretch")
    else:
        st.info("Delivery-level data is not available. Check that pressure_deliveries.csv is present and readable.")

# ─────────────────────────────────────────────────────────────────────
# PAGE 5 — METHODOLOGY
# ─────────────────────────────────────────────────────────────────────
elif page == "Methodology":
    st.markdown("""
    <div class="hero-header">
      <div class="hero-title">📋 Methodology</div>
      <div class="hero-subtitle">How pressure is defined, scored, and interpreted</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Pressure Definition ───────────────────────────────────────
    st.markdown('<div class="section-title">🔥 Pressure Classification Rules</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-box">
      <h4>What is a "Pressure Delivery"?</h4>
      <p>A delivery is classified as <b>Pressure</b> if <em>any</em> of the following conditions hold:</p>
      <ul>
        <li>🏟️ <b>Second-Innings Pressure</b> — The required run rate exceeds the current run rate by a threshold,
            indicating the batting team needs to accelerate significantly to win.</li>
        <li>🏟️ <b>First-Innings Pressure</b> — The bowling team has restricted the batting side so effectively
            that the current run rate is significantly below par, putting pressure on the batting team
            to rebuild momentum.</li>
        <li>⚰️ <b>Wickets pressure</b> — A high wicket-fall context relative to the stage of innings
            (e.g., team heavily reliant on few remaining batters).</li>
        <li>⏱️ <b>Death-overs / final-over pressure</b> — Specific phase-based criteria applied in overs 16–20.</li>
      </ul>
      <p>All other deliveries are classified as <b>Normal</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Batting Formula ───────────────────────────────────────────
    st.markdown('<div class="section-title">🏏 Batting Reliability Score Formula</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-box">
      <h4>How the Batting Reliability Score is Computed</h4>
      <p>Each eligible batter's raw performance is captured via two component scores:</p>
      <ol>
        <li><b>Pressure Score</b> — A weighted combination of:
          <ul>
            <li>Pressure Strike Rate (normalised across the eligible pool)</li>
            <li>Pressure Batting Average (normalised)</li>
            <li>Pressure Dot-Ball % (inverted — lower is better)</li>
          </ul>
        </li>
        <li><b>Improvement Score</b> — Measures how much better (or less degraded) a player performs
            under pressure <em>relative to their own normal performance</em>:
          <ul>
            <li>SR under pressure ÷ SR under normal conditions</li>
            <li>Average under pressure ÷ Average under normal conditions</li>
            <li>Dot % under pressure vs dot % under normal (inverted)</li>
          </ul>
        </li>
      </ol>
      <p>
        <b>Reliability Score = Percentile rank of (Pressure Score × w₁ + Improvement Score × w₂)</b>
        where the weights are calibrated so that absolute performance and relative improvement
        both contribute meaningfully.
      </p>
      <p><em>Scores are expressed on a 0–100 scale representing the percentile within the eligible pool.
        A score of 90 means the player outperforms 90% of eligible batters on this composite metric.</em></p>
    </div>
    """, unsafe_allow_html=True)

    # ── Bowling Formula ───────────────────────────────────────────
    st.markdown('<div class="section-title">🎳 Bowling Reliability Score Formula</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-box">
      <h4>How the Bowling Reliability Score is Computed</h4>
      <p>Analogous to batting, each eligible bowler's score combines:</p>
      <ol>
        <li><b>Pressure Score</b> — Weighted composite of:
          <ul>
            <li>Pressure Economy Rate (inverted — lower is better)</li>
            <li>Pressure Bowling Average (inverted — lower is better)</li>
            <li>Pressure Dot-Ball % (higher is better)</li>
          </ul>
        </li>
        <li><b>Improvement Score</b> — Measures whether a bowler tightens up under pressure:
          <ul>
            <li>Normal Economy ÷ Pressure Economy (ratio > 1 means bowler improves)</li>
            <li>Normal Average ÷ Pressure Average (ratio > 1 means bowler improves)</li>
            <li>Dot % increase under pressure vs normal</li>
          </ul>
        </li>
      </ol>
      <p>
        <b>Reliability Score = Percentile rank of (Pressure Score × w₁ + Improvement Score × w₂)</b>
        — same scale and interpretation as the batting score.
      </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Exposure Thresholds ───────────────────────────────────────
    st.markdown('<div class="section-title">📏 Exposure Thresholds</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-box">
      <h4>Minimum Eligibility Requirements</h4>
      <table style="width:100%;border-collapse:collapse;color:#D5E4F2;">
        <tr style="border-bottom:1px solid #20334A;">
          <th style="text-align:left;padding:0.5rem;color:#38D9E8;">Criterion</th>
          <th style="text-align:left;padding:0.5rem;color:#38D9E8;">Batters</th>
          <th style="text-align:left;padding:0.5rem;color:#38D9E8;">Bowlers</th>
        </tr>
        <tr style="border-bottom:1px solid #0C1B2D;">
          <td style="padding:0.4rem;">Minimum pressure matches</td>
          <td style="padding:0.4rem;">≥ 10 matches with pressure exposure</td>
          <td style="padding:0.4rem;">≥ 10 matches with pressure exposure</td>
        </tr>
        <tr style="border-bottom:1px solid #0C1B2D;">
          <td style="padding:0.4rem;">Minimum pressure deliveries faced/bowled</td>
          <td style="padding:0.4rem;">Sufficient balls faced in pressure overs</td>
          <td style="padding:0.4rem;">Sufficient balls bowled in pressure overs</td>
        </tr>
        <tr>
          <td style="padding:0.4rem;">Dataset years</td>
          <td style="padding:0.4rem;" colspan="2">IPL 2022, 2023, 2024, 2025, 2026</td>
        </tr>
      </table>
      <p style="margin-top:0.75rem;">
        These thresholds ensure statistical robustness and prevent small-sample outliers
        from dominating the leaderboards.
      </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Dataset Limitations ───────────────────────────────────────
    st.markdown('<div class="section-title">⚠️ Dataset Limitations & Assumptions</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-box">
      <h4>Important Caveats</h4>
      <ul>
        <li>📅 <b>Temporal scope</b>: Analysis covers IPL 2022–2026 only. Prior seasons are excluded.</li>
        <li>🧮 <b>Reliability scores are relative percentile ranks</b>, not absolute probabilities.
            A score of 92 means the player ranks in the 92nd percentile of the eligible pool —
            it does NOT mean the player succeeds 92% of the time under pressure.</li>
        <li>🔁 <b>Player roles may vary</b>: Some players appear in both batting and bowling pools.
            Their batting and bowling scores are computed and ranked <em>independently</em>.</li>
        <li>🏟️ <b>Pressure is context-defined</b>: The classification uses ball-by-ball run-rate and
            wicket data. It does not capture crowd pressure, captain decisions, or pitch conditions.</li>
        <li>📊 <b>No imputation</b>: Missing statistics are not fabricated. Players with insufficient
            data are excluded rather than estimated.</li>
        <li>🔢 <b>Rankings are fixed</b>: The rankings presented here were computed in Google Colab
            on the full dataset and are loaded as-is from the CSV files. They are not recomputed live.</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)

    # ── Score interpretation ───────────────────────────────────────
    st.markdown('<div class="section-title">📐 Score Interpretation Guide</div>', unsafe_allow_html=True)
    score_data = {
        "Score Range": ["90–100", "75–90", "60–75", "45–60", "< 45"],
        "Percentile Tier": ["Top 10%", "Top 25%", "Top 40%", "Top 55%", "Bottom 45%"],
        "Interpretation": [
            "Elite pressure performer — consistently excels under pressure",
            "Very reliable — above-average pressure performance",
            "Reliable — solid performer in pressure situations",
            "Average — inconsistent under pressure",
            "Below-average — tends to struggle under pressure",
        ],
    }
    score_df = pd.DataFrame(score_data)
    st.dataframe(score_df.set_index("Score Range"), width="stretch")

    # ── Combined leaderboard ───────────────────────────────────────
    combined = data["combined"]
    if not combined.empty:
        st.markdown('<div class="section-title">🏆 Combined Top 20 (Batters + Bowlers)</div>',
                    unsafe_allow_html=True)
        display_combined = combined.copy()
        display_combined["reliability_score"] = display_combined["reliability_score"].round(2)
        display_combined = display_combined.rename(columns={
            "rank": "Rank", "player_name": "Player",
            "player_type": "Type", "reliability_score": "Reliability Score",
        })
        st.dataframe(display_combined.set_index("Rank"), width="stretch")
