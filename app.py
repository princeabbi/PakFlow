
from pathlib import Path

import pandas as pd
import streamlit as st
import altair as alt


# ==========================================
# CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
GOLD_FILE = BASE_DIR / "data" / "gold" / "transport_daily_summary.parquet"

st.set_page_config(
    page_title="PakFlow Intelligence",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #090b18;
    --panel: #13172b;
    --panel2: #191d35;
    --border: rgba(148,163,184,.15);
    --muted: #8c96b5;
    --white: #f5f7ff;
    --purple: #9b8cff;
    --cyan: #46d9d0;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(104,72,210,.18), transparent 35%),
        radial-gradient(ellipse at 95% 65%, rgba(26,155,184,.12), transparent 35%),
        var(--bg);
    color: var(--white);
}

.block-container {
    max-width: 1600px;
    padding: 2rem 2.4rem 2rem 2.4rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#11152a,#0d1020);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .block-container {
    padding: 1.5rem 1rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

h1,h2,h3,h4 {
    color: var(--white) !important;
    letter-spacing: -.5px;
}

p {
    color: var(--muted);
}

hr {
    border-color: var(--border);
}

[data-testid="stRadio"] label {
    color: #c3c9df !important;
}

[data-testid="stRadio"] > div {
    gap: 8px;
}

[data-testid="stRadio"] label:has(input:checked) {
    background: rgba(139,115,255,.15);
    border: 1px solid rgba(139,115,255,.35);
    border-radius: 9px;
    padding: 8px;
}

.stTextInput input, .stDateInput input {
    background: #191e35;
    color: white;
    border: 1px solid #303956;
    border-radius: 9px;
}

.stButton button, .stDownloadButton button {
    background: linear-gradient(100deg,#7160e8,#9a68ed);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(19,23,43,.78);
    border: 1px solid var(--border);
    border-radius: 16px;
}

[data-testid="stMetric"] {
    display: none;
}

#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# REUSABLE HTML COMPONENTS
# ==========================================

def panel_title(title, subtitle=""):
    st.markdown(
        f"""
        <div style="margin-bottom:15px">
            <div style="font-size:16px;font-weight:700;color:#f5f7ff">
                {title}
            </div>
            <div style="font-size:11px;color:#8994b3;margin-top:5px">
                {subtitle}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def kpi_card(label, value, icon, accent, description):
    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,#1b203c,#14182c);
            border:1px solid {accent}55;
            border-radius:15px;
            padding:20px;
            min-height:135px;
            box-shadow:0 8px 30px rgba(0,0,0,.15);
        ">
            <div style="display:flex;justify-content:space-between">
                <span style="font-size:12px;color:#a2abc6">{label}</span>
                <span style="
                    background:{accent}22;
                    color:{accent};
                    padding:7px 10px;
                    border-radius:9px;
                    font-size:17px;
                ">{icon}</span>
            </div>
            <div style="
                font-size:25px;
                font-weight:800;
                color:#ffffff;
                margin-top:15px;
                letter-spacing:-.8px;
            ">{value}</div>
            <div style="font-size:10px;color:#8b96b4;margin-top:7px">
                {description}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.markdown("""
<div style="padding:12px 5px 20px">
    <div style="font-size:26px;font-weight:800;color:white">
        <span style="color:#9c8aff">◈</span> PakFlow
    </div>
    <div style="font-size:10px;letter-spacing:2px;color:#8994b3">
        TRANSPORT INTELLIGENCE
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown(
    "<div style='font-size:10px;color:#7783a5;letter-spacing:2px'>WORKSPACE</div>",
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Data Explorer"],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("### SYSTEM HEALTH")

st.sidebar.markdown("""
<div style="
    background:#192b2c;
    border:1px solid #285b51;
    padding:12px;
    border-radius:10px;
">
    <span style="color:#43d9a3">●</span>
    <span style="color:#d2f5e7;font-size:12px;font-weight:600">
        Analytics Available
    </span>
    <div style="font-size:10px;color:#83b9a5;margin-top:5px">
        Gold layer connected
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.caption("Peshawar Urban Transport")
st.sidebar.caption("PakFlow • 2026")


# ==========================================
# LOAD DATA
# ==========================================

if not GOLD_FILE.exists():
    st.error("Gold file not found. Run your pipeline first.")
    st.stop()

df = pd.read_parquet(GOLD_FILE)

if df.empty:
    st.warning("No analytics data available.")
    st.stop()

df["batch_date"] = pd.to_datetime(df["batch_date"])


# ==========================================
# FILTERS
# ==========================================

st.sidebar.markdown("### DATE FILTER")

min_date = df["batch_date"].min().date()
max_date = df["batch_date"].max().date()

date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    data = df[
        (df["batch_date"].dt.date >= start_date)
        & (df["batch_date"].dt.date <= end_date)
    ].copy()
else:
    data = df[
        df["batch_date"].dt.date == date_range
    ].copy()

if data.empty:
    st.warning("No records for selected dates.")
    st.stop()


# ==========================================
# HEADER
# ==========================================

head1, head2 = st.columns([3, 1])

with head1:
    st.markdown("""
    <div style="margin-bottom:5px">
        <div style="font-size:29px;font-weight:800;color:#fff">
            Transport Intelligence
        </div>
        <div style="font-size:12px;color:#8e99b7;margin-top:5px">
            Peshawar Urban Transportation Analytics Platform
        </div>
    </div>
    """, unsafe_allow_html=True)

with head2:
    st.markdown("""
    <div style="
        text-align:right;
        padding:10px;
        background:#172b2b;
        border:1px solid #28564e;
        border-radius:10px;
        margin-top:5px;
    ">
        <span style="color:#43d9a3;font-size:12px">● SYSTEM ONLINE</span>
    </div>
    """, unsafe_allow_html=True)

st.divider()


# ==========================================
# KPI CALCULATIONS
# ==========================================

records = int(data["total_records"].sum())
passengers = int(data["total_passengers"].sum())
fare = int(data["total_fare_pkr"].sum())

speed = (
    (data["average_speed_kmh"] * data["total_records"]).sum()
    / records
    if records else 0
)


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.markdown(
        "<div style='font-size:17px;font-weight:700;margin:10px 0 15px'>"
        "Performance Overview</div>",
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi_card(
            "TOTAL RECORDS",
            f"{records:,}",
            "▤",
            "#9b8cff",
            "Transport events processed"
        )

    with c2:
        kpi_card(
            "TOTAL PASSENGERS",
            f"{passengers:,}",
            "♙",
            "#45d9d0",
            "Passengers recorded"
        )

    with c3:
        kpi_card(
            "AVERAGE SPEED",
            f"{speed:.2f} km/h",
            "↗",
            "#f3b96a",
            "Average vehicle speed"
        )

    with c4:
        kpi_card(
            "TOTAL FARE",
            f"PKR {fare:,}",
            "◈",
            "#e58cce",
            "Total fare collected"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # CHART DATA

    chart_data = data.sort_values("batch_date").copy()

    chart_data["date_label"] = (
        chart_data["batch_date"].dt.strftime("%b %d")
    )

    left, right = st.columns([1.15, 1])

    with left:
        with st.container(border=True):
            panel_title(
                "Passenger Growth",
                "Daily passenger volume"
            )

            passenger_chart = alt.Chart(chart_data).mark_bar(
                cornerRadiusTopLeft=7,
                cornerRadiusTopRight=7,
                color="#8e7cff"
            ).encode(
                x=alt.X("date_label:N", title=None),
                y=alt.Y("total_passengers:Q", title="Passengers"),
                tooltip=["date_label", "total_passengers"]
            ).properties(
                height=280,
                background="#13172b"
            ).configure_view(
                strokeOpacity=0
            ).configure_axis(
                labelColor="#a8b3d1",
                titleColor="#a8b3d1",
                gridColor="#29324b",
                domainColor="#29324b"
            )

            st.altair_chart(
                passenger_chart,
                use_container_width=True
            )

    with right:
        with st.container(border=True):
            panel_title(
                "Fare Collection",
                "Daily transport revenue"
            )

            fare_chart = alt.Chart(chart_data).mark_line(
                color="#43d9d0",
                strokeWidth=3,
                point=alt.OverlayMarkDef(
                    filled=True,
                    color="#43d9d0",
                    size=100
                )
            ).encode(
                x=alt.X("date_label:N", title=None),
                y=alt.Y("total_fare_pkr:Q", title="Fare (PKR)"),
                tooltip=["date_label", "total_fare_pkr"]
            ).properties(
                height=280,
                background="#13172b"
            ).configure_view(
                strokeOpacity=0
            ).configure_axis(
                labelColor="#a8b3d1",
                titleColor="#a8b3d1",
                gridColor="#29324b",
                domainColor="#29324b"
            )

            st.altair_chart(
                fare_chart,
                use_container_width=True
            )

    # LOWER PANELS

    st.markdown("<br>", unsafe_allow_html=True)

    lower1, lower2 = st.columns([1, 1])

    with lower1:
        with st.container(border=True):
            panel_title(
                "Daily Passenger Distribution",
                "Passenger contribution by date"
            )

            distribution = alt.Chart(chart_data).mark_arc(
                innerRadius=65,
                outerRadius=105
            ).encode(
                theta=alt.Theta(
                    "total_passengers:Q",
                    stack=True
                ),
                color=alt.Color(
                    "date_label:N",
                    scale=alt.Scale(
                        scheme="tableau20"
                    ),
                    legend=alt.Legend(
                        title="Date",
                        labelColor="#c5cde2"
                    )
                ),
                tooltip=["date_label", "total_passengers"]
            ).properties(
                height=260,
                background="#13172b"
            )

            st.altair_chart(
                distribution,
                use_container_width=True
            )

    with lower2:
        with st.container(border=True):
            panel_title(
                "Transport Insights",
                "Summary of selected period"
            )

            highest = chart_data.loc[
                chart_data["total_passengers"].idxmax()
            ]

            lowest = chart_data.loc[
                chart_data["total_passengers"].idxmin()
            ]

            st.markdown(f"""
            <div style="padding:12px 0;border-bottom:1px solid #29324b">
                <div style="color:#8f9ab8;font-size:11px">
                    HIGHEST PASSENGER DAY
                </div>
                <div style="color:#fff;font-size:21px;font-weight:700;margin-top:5px">
                    {int(highest['total_passengers']):,}
                </div>
                <div style="color:#9b8cff;font-size:11px">
                    {highest['batch_date'].strftime('%d %B %Y')}
                </div>
            </div>

            <div style="padding:15px 0;border-bottom:1px solid #29324b">
                <div style="color:#8f9ab8;font-size:11px">
                    LOWEST PASSENGER DAY
                </div>
                <div style="color:#fff;font-size:21px;font-weight:700;margin-top:5px">
                    {int(lowest['total_passengers']):,}
                </div>
                <div style="color:#43d9d0;font-size:11px">
                    {lowest['batch_date'].strftime('%d %B %Y')}
                </div>
            </div>

            <div style="padding:15px 0">
                <div style="color:#8f9ab8;font-size:11px">
                    DAILY AVERAGE PASSENGERS
                </div>
                <div style="color:#fff;font-size:21px;font-weight:700;margin-top:5px">
                    {passengers / len(data):,.0f}
                </div>
            </div>
            """, unsafe_allow_html=True)

    # SUMMARY TABLE

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container(border=True):
        panel_title(
            "Daily Transport Summary",
            "Processed Gold layer records"
        )

        display_data = data.copy()
        display_data["batch_date"] = (
            display_data["batch_date"].dt.strftime("%Y-%m-%d")
        )

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "↓ Export CSV Report",
            data=display_data.to_csv(index=False).encode("utf-8"),
            file_name="pakflow_report.csv",
            mime="text/csv"
        )


# ==========================================
# DATA EXPLORER
# ==========================================

elif page == "Data Explorer":

    st.markdown("## Data Explorer")
    st.caption("Explore your daily transport analytics.")

    search = st.text_input(
        "Search by batch date",
        placeholder="Search date..."
    )

    display_data = data.copy()
    display_data["batch_date"] = (
        display_data["batch_date"].dt.strftime("%Y-%m-%d")
    )

    if search:
        display_data = display_data[
            display_data["batch_date"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.write(f"Found {len(display_data)} records")

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "↓ Download CSV",
        data=display_data.to_csv(index=False).encode("utf-8"),
        file_name="pakflow_data.csv",
        mime="text/csv"
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<br>
<div style="
    text-align:center;
    color:#66718e;
    font-size:10px;
    letter-spacing:2px;
    padding:15px;
">
    PAKFLOW INTELLIGENCE • BUILT FOR PESHAWAR
</div>
""", unsafe_allow_html=True)
