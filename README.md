# 🏏 IPL Pressure Analytics Dashboard
### Pressure-Reliable Player Identification · 2022–2026

A professional, interactive analytics dashboard that identifies the most **pressure-reliable batters and bowlers** in the Indian Premier League from 2022 to 2026 using ball-by-ball data.

---

## 📂 Project Structure

```
IPL_Pressure_Analytics/
├── app.py                      # Main Streamlit dashboard
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── ipl_dashboard_data/
    ├── top_10_batters.csv       # Top 10 pressure-reliable batters
    ├── top_10_bowlers.csv       # Top 10 pressure-reliable bowlers
    ├── combined_top20.csv       # Combined leaderboard (batters + bowlers)
    ├── eligible_batters.csv     # All eligible batters with full stats
    ├── eligible_bowlers.csv     # All eligible bowlers with full stats
    ├── season_pressure.csv      # Season-wise pressure delivery summary
    ├── pressure_distribution.csv# Normal vs pressure delivery breakdown
    └── pressure_deliveries.csv  # Ball-by-ball raw data (87,673 rows)
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.9+
- pip

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Launch the dashboard

```bash
# From inside the IPL_Pressure_Analytics/ folder:
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`.

---

## 📊 Dashboard Pages

| Page | Description |
|------|-------------|
| 🏠 **Overview** | KPI cards, top players, season trends, pressure distribution |
| 🏏 **Batting Analysis** | Top 10 batters, leaderboard, scatter plots, player comparison |
| 🎳 **Bowling Analysis** | Top 10 bowlers, radar chart, economy vs average plots |
| 📊 **Pressure Analysis** | Delivery-level filtering, innings breakdown, runs distribution |
| 📋 **Methodology** | Pressure rules, scoring formulas, eligibility thresholds |

---

## 🔬 Methodology Summary

### Pressure Definition
A delivery is **Pressure** if any of:
- 2nd innings: required run rate significantly exceeds current run rate
- 1st innings: current run rate significantly below par
- High wicket-fall context
- Death-overs phase criteria

### Reliability Score
- Percentile rank (0–100) within the eligible player pool
- Combines **Pressure Score** (absolute performance under pressure) and **Improvement Score** (performance relative to the player's normal baseline)
- **Not a probability** — a score of 90 means the player outperforms 90% of eligible peers

### Eligibility
- Minimum **10 matches** with meaningful pressure exposure
- Covers IPL **2022–2026** ball-by-ball data

---

## ⚠️ Important Notes

- Rankings and statistics are **pre-computed** from Google Colab analysis. The dashboard is a **read-only viewer** — no data is modified.
- Batting and bowling rankings are **entirely separate** (a player can appear in both).
- Reliability scores are **relative**, not absolute.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Streamlit](https://streamlit.io) | Dashboard framework |
| [Pandas](https://pandas.pydata.org) | Data manipulation |
| [Plotly](https://plotly.com/python/) | Interactive charts |
| Streamlit theme + custom CSS | Premium dark-navy visual design |

---

*Built for the IPL Pressure Analytics Hackathon · RR Edition*
