
import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Zippto | Night Owl Intelligence",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
RAW_DIR = BASE_DIR / "data" / "raw"

ORDERS_PATH = PROCESSED_DIR / "orders_cleaned.csv"
COST_SHEET_PATH = RAW_DIR / "cost_sheet.json"
RIDER_COST_PATH = RAW_DIR / "cost_rider_by_hour.csv"
STORES_PATH = RAW_DIR / "stores.csv"
EXPERIMENT_PATH = RAW_DIR / "experiment_assignment.csv"


# =========================================================
# 2. ZIPPTO DESIGN SYSTEM
# =========================================================

C = {
    "background": "#FFFCFD",
    "surface": "#FFFFFF",
    "surface_alt": "#FAF3F7",
    "border": "#EADDE5",
    "text": "#493A78",
    "muted": "#887C91",

    # Selected theme colours
    "rose": "#AD667F",       # Vintage Rose
    "pink": "#E6B5CC",
    "blush": "#F4C6C6",
    "olive": "#B3C49A",      # Pistachio
    "coral": "#F5928C",
    "plum": "#493A78",
    "light_plum": "#8C7CB5",
    "grey": "#B8AEB9",
}

# Distinct colours for categorical charts
CATEGORY_COLORS = [
    "#AD667F",
    "#B3C49A",
    "#F5928C",
    "#493A78",
    "#E6B5CC",
    "#8C7CB5",
]

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {{
        font-family: 'DM Sans', sans-serif;
    }}

    .stApp {{
        background-color: {C["background"]};
        color: {C["text"]};
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

   [data-testid="stSidebar"] {{
    background: linear-gradient(
        180deg,
        #FFF1F4 0%,
        #FBE8ED 50%,
        #F5E1E8 100%
    );
    border-right: 1px solid {C["border"]};
}}

    [data-testid="stSidebar"] * {{
        color: {C["text"]};
    }}

    h1, h2, h3 {{
        color: {C["text"]};
        font-family: 'DM Sans', sans-serif;
    }}

    h1 {{
        font-weight: 700;
        letter-spacing: -1.2px;
    }}

    [data-testid="stMetric"] {{
        background: {C["surface"]};
        border: 1px solid {C["border"]};
        padding: 18px 20px;
        border-radius: 14px;
        box-shadow: 0 3px 12px rgba(73, 58, 120, 0.035);
    }}

    [data-testid="stMetricLabel"] {{
        color: {C["muted"]};
        font-size: 13px;
    }}

    [data-testid="stMetricValue"] {{
        color: {C["text"]};
        font-weight: 700;
    }}

    div[data-testid="stTabs"] button {{
        color: {C["muted"]};
        font-weight: 600;
    }}

    div[data-testid="stTabs"] button[aria-selected="true"] {{
        color: {C["rose"]};
        border-bottom-color: {C["rose"]};
    }}

   .hero {{
    padding: 24px 28px;
    background: linear-gradient(
        110deg,
        #F3DCE5 0%,
        #F8E9ED 35%,
        #FDF4F3 65%,
        #E5EDD9 100%
    );
    border: 1px solid {C["border"]};
    border-radius: 18px;
    margin-bottom: 22px;
}}
    .hero-title {{
        font-size: 31px;
        font-weight: 700;
        color: {C["rose"]};
        letter-spacing: -1px;
    }}

    .hero-subtitle {{
        color: {C["muted"]};
        font-size: 14px;
        margin-top: 5px;
    }}

    .section-label {{
        color: {C["rose"]};
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 4px;
    }}

    .insight {{
        background: {C["surface_alt"]};
        border-left: 4px solid {C["rose"]};
        border-radius: 8px;
        padding: 15px 18px;
        color: {C["text"]};
        font-size: 14px;
        line-height: 1.6;
        margin: 8px 0 14px 0;
    }}

    .positive {{
        border-left-color: #91A77A;
    }}

    .negative {{
        border-left-color: {C["coral"]};
    }}

    .small-note {{
        font-size: 12px;
        color: {C["muted"]};
    }}

    hr {{
        border-color: {C["border"]};
    }}
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 3. HELPER FUNCTIONS
# =========================================================

def find_column(df, candidates):
    """Find a column using possible column-name variations."""

    lookup = {
        str(c).lower().strip(): c
        for c in df.columns
    }

    for candidate in candidates:
        if candidate.lower().strip() in lookup:
            return lookup[candidate.lower().strip()]

    return None


def money(value):
    if pd.isna(value):
        return "—"
    return f"₹{value:,.2f}"


def percentage(value):
    if pd.isna(value):
        return "—"
    return f"{value:.2f}%"


def safe_ratio(numerator, denominator):
    return numerator / denominator if denominator else 0


def style_chart(fig, height=390):
    """Apply the common Zippto appearance to Plotly charts."""

    fig.update_layout(
        height=height,
        paper_bgcolor=C["surface"],
        plot_bgcolor=C["surface"],
        font=dict(
            family="DM Sans",
            color=C["text"],
            size=12
        ),
        title_font=dict(
            size=16,
            color=C["text"]
        ),
        margin=dict(
            l=15,
            r=15,
            t=55,
            b=25
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_color=C["text"]
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor=C["border"],
        tickfont=dict(color=C["muted"])
    )

    fig.update_yaxes(
        gridcolor="#F0E8ED",
        zerolinecolor=C["border"],
        tickfont=dict(color=C["muted"])
    )

    return fig


def show_section(label, title):
    st.markdown(
        f'<div class="section-label">{label}</div>',
        unsafe_allow_html=True
    )
    st.subheader(title)


# =========================================================
# 4. LOAD DATA
# =========================================================

@st.cache_data
def load_orders():

    df = pd.read_csv(ORDERS_PATH)

    required = [
        "order_id",
        "customer_id",
        "created_at_ist",
        "city_clean",
        "status",
        "gmv",
        "hour_band"
    ]

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    df["created_at_ist"] = pd.to_datetime(
        df["created_at_ist"],
        errors="coerce",
        utc=True
    ).dt.tz_convert("Asia/Kolkata")

    df["gmv"] = pd.to_numeric(
        df["gmv"],
        errors="coerce"
    ).fillna(0)

    df["order_hour"] = (
        df["created_at_ist"].dt.hour
    )

    df["order_date"] = (
        df["created_at_ist"].dt.date
    )

    # Night means 00:00 through 03:59 IST.
    df["hour_band"] = np.where(
        df["order_hour"].between(0, 3),
        "Night",
        "Day"
    )

    df["city_clean"] = (
        df["city_clean"].astype(str)
    )

    return df


@st.cache_data
def load_optional_csv(path):

    if path.exists():
        return pd.read_csv(path)

    return None


@st.cache_data
def load_cost_sheet():

    if COST_SHEET_PATH.exists():

        with open(
            COST_SHEET_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    return None


try:
    orders = load_orders()

except Exception as e:
    st.error(
        f"Unable to load the cleaned orders dataset: {e}"
    )
    st.stop()


stores = load_optional_csv(STORES_PATH)
rider_costs = load_optional_csv(RIDER_COST_PATH)
experiment = load_optional_csv(EXPERIMENT_PATH)
cost_sheet = load_cost_sheet()


# =========================================================
# 5. BASE ANALYSIS DATA
# =========================================================

delivered = orders[
    orders["status"].astype(str).str.upper()
    == "DELIVERED"
].copy()

LAUNCH_DATE = pd.Timestamp(
    "2026-09-28"
).date()

since_launch = delivered[
    delivered["order_date"] >= LAUNCH_DATE
].copy()

if since_launch.empty:
    st.warning(
        "No delivered orders found after the launch date."
    )
    st.stop()


# =========================================================
# 6. SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("## 🌙 ZIP P T O")
st.sidebar.caption("NIGHT OWL INTELLIGENCE")
st.sidebar.divider()

cities = ["All Cities"] + sorted(
    since_launch["city_clean"]
    .dropna()
    .unique()
    .tolist()
)

selected_city = st.sidebar.selectbox(
    "City",
    cities
)

hour_options = [
    "All Hours",
    "Night",
    "Day"
]

selected_hour = st.sidebar.selectbox(
    "Hour Band",
    hour_options
)

minimum_date = min(since_launch["order_date"])
maximum_date = max(since_launch["order_date"])

selected_dates = st.sidebar.date_input(
    "Analysis Period",
    value=(minimum_date, maximum_date),
    min_value=minimum_date,
    max_value=maximum_date
)

if isinstance(selected_dates, (tuple, list)):

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates

    elif len(selected_dates) == 1:
        start_date = end_date = selected_dates[0]

    else:
        start_date = minimum_date
        end_date = maximum_date

else:
    start_date = end_date = selected_dates


filtered = since_launch[
    since_launch["order_date"].between(
        start_date,
        end_date
    )
].copy()

if selected_city != "All Cities":

    filtered = filtered[
        filtered["city_clean"] == selected_city
    ].copy()

if selected_hour != "All Hours":

    filtered = filtered[
        filtered["hour_band"] == selected_hour
    ].copy()

if filtered.empty:
    st.warning(
        "No orders match the selected filters."
    )
    st.stop()


# =========================================================
# 7. HEADER
# =========================================================

st.markdown(
"""
<div class="hero">
<div class="section-label">BUSINESS INTELLIGENCE · INDIA</div>
<div class="hero-title">Zippto Night Owl Analytics</div>
<div class="hero-subtitle">
Understanding demand, customer behaviour, delivery
performance and the economics of late-night operations.
</div>
</div>
""",
unsafe_allow_html=True
)

# =========================================================
# 8. COMMON METRICS
# =========================================================

total_orders = len(filtered)

total_gmv = filtered["gmv"].sum()

aov = filtered["gmv"].mean()

night_orders = filtered[
    filtered["hour_band"] == "Night"
]

day_orders = filtered[
    filtered["hour_band"] == "Day"
]

night_share = safe_ratio(
    len(night_orders),
    total_orders
) * 100


if "delivered_minutes" in filtered.columns:

    filtered["delivered_minutes"] = pd.to_numeric(
        filtered["delivered_minutes"],
        errors="coerce"
    )

if "promised_minutes" in filtered.columns:

    filtered["promised_minutes"] = pd.to_numeric(
        filtered["promised_minutes"],
        errors="coerce"
    )


if (
    "delivered_minutes" in filtered.columns
    and "promised_minutes" in filtered.columns
):

    valid_delivery = filtered.dropna(
        subset=[
            "delivered_minutes",
            "promised_minutes"
        ]
    )

    on_time_rate = (
        (
            valid_delivery["delivered_minutes"]
            <= valid_delivery["promised_minutes"]
        ).mean() * 100
        if not valid_delivery.empty else 0
    )

else:
    on_time_rate = np.nan


# =========================================================
# 9. PREPARE CONTRIBUTION MARGIN
# =========================================================

@st.cache_data
def build_margin_data(
    orders_df,
    rider_df,
    stores_df,
    costs
):

    if (
        rider_df is None
        or stores_df is None
        or costs is None
    ):
        return None

    required_order_columns = [
        "order_id",
        "store_id",
        "customer_id",
        "created_at_ist",
        "city_clean",
        "status",
        "gmv",
        "hour_band"
    ]

    if not all(
        c in orders_df.columns
        for c in required_order_columns
    ):
        return None

    hour_col = find_column(
        rider_df,
        ["hour", "order_hour", "hour_of_day"]
    )

    rider_col = find_column(
        rider_df,
        [
            "rider_cost",
            "rider_cost_inr",
            "cost_per_order",
            "cost",
            "rider_cost_per_order"
        ]
    )

    store_id_col = find_column(
        stores_df,
        ["store_id"]
    )

    night_enabled_col = find_column(
        stores_df,
        ["night_enabled", "is_night_enabled"]
    )

    if not all([
        hour_col,
        rider_col,
        store_id_col,
        night_enabled_col
    ]):
        return None

    margin = orders_df.copy()

    margin["status"] = (
        margin["status"].astype(str).str.upper()
    )

    delivered_margin = margin[
        margin["status"] == "DELIVERED"
    ].copy()

    refunds = margin[
        margin["status"] == "REFUNDED"
    ].copy()

    # Match refund rows to their original order IDs.
    refunds["base_order_id"] = (
        refunds["order_id"]
        .astype(str)
        .str.replace(r"-R$", "", regex=True)
    )

    refund_by_order = (
        refunds.groupby("base_order_id")["gmv"]
        .sum()
        .rename("refund_gmv")
    )

    delivered_margin["order_id"] = (
        delivered_margin["order_id"].astype(str)
    )

    delivered_margin = delivered_margin.merge(
        refund_by_order,
        left_on="order_id",
        right_index=True,
        how="left"
    )

    delivered_margin["refund_gmv"] = (
        delivered_margin["refund_gmv"].fillna(0)
    )

    gross_margin = float(
        costs.get("gross_margin_on_goods", 0.22)
    )

    packaging_cost = float(
        costs.get("packaging_cost_per_order", 7)
    )

    night_store_cost = float(
        costs.get(
            "night_store_cost_per_store_per_night_inr",
            2300
        )
    )

    rider_map = rider_df[
        [hour_col, rider_col]
    ].copy()

    rider_map[hour_col] = pd.to_numeric(
        rider_map[hour_col],
        errors="coerce"
    )

    rider_map[rider_col] = pd.to_numeric(
        rider_map[rider_col],
        errors="coerce"
    )

    rider_map = rider_map.dropna()

    rider_lookup = dict(
        zip(
            rider_map[hour_col].astype(int),
            rider_map[rider_col]
        )
    )

    delivered_margin["order_hour"] = (
        delivered_margin["created_at_ist"].dt.hour
    )

    delivered_margin["rider_cost"] = (
        delivered_margin["order_hour"].map(
            rider_lookup
        )
    )

    if delivered_margin["rider_cost"].isna().any():
        return None

    discount_col = find_column(
        delivered_margin,
        ["discount", "discount_amount"]
    )

    delivery_fee_col = find_column(
        delivered_margin,
        ["delivery_fee", "delivery_charge"]
    )

    if discount_col:

        delivered_margin["discount_value"] = (
            pd.to_numeric(
                delivered_margin[discount_col],
                errors="coerce"
            ).fillna(0)
        )

    else:
        delivered_margin["discount_value"] = 0

    if delivery_fee_col:

        delivered_margin["delivery_fee_value"] = (
            pd.to_numeric(
                delivered_margin[delivery_fee_col],
                errors="coerce"
            ).fillna(0)
        )

    else:
        delivered_margin["delivery_fee_value"] = 0

    delivered_margin["net_revenue"] = (
        gross_margin
        * (
            delivered_margin["gmv"]
            - delivered_margin["discount_value"]
            + delivered_margin["refund_gmv"]
        )
        + delivered_margin["delivery_fee_value"]
    )

    # Attach store eligibility without losing order indexes.
    store_data = stores_df[
        [store_id_col, night_enabled_col]
    ].copy()

    store_data[night_enabled_col] = (
        store_data[night_enabled_col]
        .astype(str)
        .str.lower()
        .isin(["true", "1", "yes"])
    )

    delivered_margin = delivered_margin.merge(
        store_data,
        left_on="store_id",
        right_on=store_id_col,
        how="left",
        validate="many_to_one"
    )

    delivered_margin["night_store_cost"] = 0.0

    delivered_margin["order_date"] = (
        delivered_margin["created_at_ist"].dt.date
    )

    # Allocate the store's nightly cost across its orders.
    enabled = delivered_margin[
        (delivered_margin["hour_band"] == "Night")
        & (delivered_margin[night_enabled_col] == True)
    ].copy()

    if not enabled.empty:

        store_night_counts = (
            enabled.groupby(
                ["store_id", "order_date"]
            )["order_id"]
            .transform("count")
        )

        enabled["night_store_cost"] = (
            night_store_cost / store_night_counts
        )

        delivered_margin.loc[
            enabled.index,
            "night_store_cost"
        ] = enabled["night_store_cost"].values

    delivered_margin["packaging_cost"] = (
        packaging_cost
    )

    delivered_margin["contribution_margin"] = (
        delivered_margin["net_revenue"]
        - delivered_margin["rider_cost"]
        - delivered_margin["packaging_cost"]
        - delivered_margin["night_store_cost"]
    )

    return delivered_margin


margin_data = build_margin_data(
    orders,
    rider_costs,
    stores,
    cost_sheet
)


# =========================================================
# 10. PREPARE EXPERIMENT DATA
# =========================================================

def build_experiment_data(
    experiment_df,
    delivered_df
):

    if experiment_df is None:
        return None

    customer_col = find_column(
        experiment_df,
        ["customer_id"]
    )

    group_col = find_column(
        experiment_df,
        [
            "experiment_group",
            "group",
            "variant"
        ]
    )

    if not customer_col or not group_col:
        return None

    assignment = experiment_df[
        [customer_col, group_col]
    ].copy()

    assignment.columns = [
        "customer_id",
        "experiment_group"
    ]

    assignment["experiment_group"] = (
        assignment["experiment_group"]
        .astype(str)
        .str.lower()
    )

    night = delivered_df[
        delivered_df["hour_band"] == "Night"
    ].copy()

    customer_orders = (
        night.groupby("customer_id")
        .agg(
            night_orders=("order_id", "count"),
            night_gmv=("gmv", "sum")
        )
        .reset_index()
    )

    result = assignment.merge(
        customer_orders,
        on="customer_id",
        how="left"
    )

    result["night_orders"] = (
        result["night_orders"].fillna(0)
    )

    result["night_gmv"] = (
        result["night_gmv"].fillna(0)
    )

    result["converted"] = (
        result["night_orders"] > 0
    ).astype(int)

    return result


experiment_data = build_experiment_data(
    experiment,
    delivered
)


# =========================================================
# 11. NAVIGATION
# =========================================================

tabs = st.tabs([
    "Executive Overview",
    "Demand Intelligence",
    "Profitability",
    "Customer & Experiment",
    "Operations"
])


# =========================================================
# TAB 1: EXECUTIVE OVERVIEW
# =========================================================

with tabs[0]:

    show_section(
        "01 / BUSINESS PERFORMANCE",
        "Executive Overview"
    )

    st.caption(
        "A consolidated view of Zippto's post-launch business performance."
    )

    k1, k2, k3, k4, k5 = st.columns(5)

    k1.metric(
        "Delivered Orders",
        f"{total_orders:,}"
    )

    k2.metric(
        "Gross GMV",
        money(total_gmv)
    )

    k3.metric(
        "Average Order Value",
        money(aov)
    )

    k4.metric(
        "Night Order Share",
        percentage(night_share)
    )

    k5.metric(
        "On-time Delivery",
        percentage(on_time_rate)
    )

    st.divider()

    left, right = st.columns([1.45, 1])

    with left:

        show_section(
            "CITY COMPARISON",
            "Night vs Day Order Volume"
        )

        city_volume = (
            since_launch.groupby(
                ["city_clean", "hour_band"]
            )
            .size()
            .reset_index(name="orders")
        )

        if selected_city != "All Cities":

            city_volume = city_volume[
                city_volume["city_clean"] == selected_city
            ]

        fig = px.bar(
            city_volume,
            x="city_clean",
            y="orders",
            color="hour_band",
            barmode="group",
            color_discrete_map={
                "Night": C["rose"],
                "Day": C["olive"]
            },
            labels={
                "city_clean": "City",
                "orders": "Delivered Orders",
                "hour_band": "Hour Band"
            }
        )

        fig.update_layout(bargap=0.35)

        st.plotly_chart(
            style_chart(fig, 390),
            use_container_width=True
        )

    with right:

        show_section(
            "BUSINESS MIX",
            "Order Composition"
        )

        composition = pd.DataFrame({
            "Hour Band": ["Night", "Day"],
            "Orders": [
                len(night_orders),
                len(day_orders)
            ]
        })

        fig = px.pie(
            composition,
            names="Hour Band",
            values="Orders",
            hole=0.68,
            color="Hour Band",
            color_discrete_map={
                "Night": C["rose"],
                "Day": C["olive"]
            }
        )

        fig.update_traces(
            textposition="outside",
            textinfo="percent",
            marker=dict(
                line=dict(
                    color="white",
                    width=3
                )
            )
        )

        st.plotly_chart(
            style_chart(fig, 390),
            use_container_width=True
        )

    st.divider()

    show_section(
        "EXECUTIVE SIGNALS",
        "What the numbers are telling us"
    )

    night_aov = (
        night_orders["gmv"].mean()
        if not night_orders.empty else 0
    )

    day_aov = (
        day_orders["gmv"].mean()
        if not day_orders.empty else 0
    )

    if day_aov:

        aov_gap = (
            (night_aov - day_aov)
            / day_aov * 100
        )

    else:
        aov_gap = 0

    if margin_data is not None:

        margin_filtered = margin_data[
            margin_data["order_id"].isin(
                filtered["order_id"]
            )
        ]

        night_margin = (
            margin_filtered[
                margin_filtered["hour_band"] == "Night"
            ]["contribution_margin"].mean()
        )

        day_margin = (
            margin_filtered[
                margin_filtered["hour_band"] == "Day"
            ]["contribution_margin"].mean()
        )

    else:
        night_margin = np.nan
        day_margin = np.nan

    col_a, col_b = st.columns(2)

    with col_a:

        st.markdown(
            f"""
            <div class="insight">
                <b>Customer demand</b><br>
                Night orders account for {night_share:.2f}% of
                selected delivered orders. Night AOV is
                {abs(aov_gap):.2f}% {'lower' if aov_gap < 0 else 'higher'}
                than day AOV.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_b:

        if pd.notna(night_margin):

            st.markdown(
                f"""
                <div class="insight negative">
                    <b>Unit economics</b><br>
                    Average night contribution margin is
                    {money(night_margin)} per order, compared with
                    {money(day_margin)} during the day.
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.info(
                "Load the cost files to display contribution margin insights."
            )


# =========================================================
# TAB 2: DEMAND INTELLIGENCE
# =========================================================

with tabs[1]:

    show_section(
        "02 / CUSTOMER DEMAND",
        "Demand Intelligence"
    )

    st.caption(
        "Understand when customers order and how demand differs across cities."
    )

    hourly = (
        filtered.groupby("order_hour")
        .size()
        .reindex(range(24), fill_value=0)
        .reset_index(name="orders")
    )

    hourly["period"] = np.where(
        hourly["order_hour"].between(0, 3),
        "Night",
        "Day"
    )

    left, right = st.columns([1.4, 1])

    with left:

        show_section(
            "HOURLY PATTERN",
            "24-hour Demand Curve"
        )

        fig = px.area(
            hourly,
            x="order_hour",
            y="orders",
            color="period",
            color_discrete_map={
                "Night": C["rose"],
                "Day": C["olive"]
            },
            markers=True,
            labels={
                "order_hour": "Hour of Day",
                "orders": "Delivered Orders",
                "period": "Period"
            }
        )

        fig.update_traces(
            line_width=3,
            fill="tozeroy",
            opacity=0.7
        )

        fig.update_xaxes(
            tickmode="linear",
            dtick=2,
            title="Hour (IST)"
        )

        st.plotly_chart(
            style_chart(fig, 390),
            use_container_width=True
        )

    with right:

        show_section(
            "ORDER VALUE",
            "City-wise Average Order Value"
        )

        aov_city = (
            filtered.groupby(
                ["city_clean", "hour_band"]
            )["gmv"]
            .mean()
            .reset_index(name="aov")
        )

        fig = px.bar(
            aov_city,
            x="city_clean",
            y="aov",
            color="hour_band",
            barmode="group",
            color_discrete_map={
                "Night": C["rose"],
                "Day": C["olive"]
            },
            labels={
                "city_clean": "City",
                "aov": "Average Order Value (₹)",
                "hour_band": "Hour Band"
            }
        )

        st.plotly_chart(
            style_chart(fig, 390),
            use_container_width=True
        )

    st.divider()

    show_section(
        "DEMAND CONCENTRATION",
        "City × Hour Demand Heatmap"
    )

    heatmap_data = (
        filtered.groupby(
            ["city_clean", "order_hour"]
        )
        .size()
        .reset_index(name="orders")
        .pivot(
            index="city_clean",
            columns="order_hour",
            values="orders"
        )
        .reindex(
            columns=range(24),
            fill_value=0
        )
        .fillna(0)
    )

    # Use a square-root scale to make differences
    # between lower-volume cells easier to see.
    heatmap_values = np.sqrt(
        heatmap_data.values.astype(float)
    )

    fig = go.Figure(
        data=go.Heatmap(
            z=heatmap_values,
            x=[
                f"{h:02d}:00"
                for h in heatmap_data.columns
            ],
            y=heatmap_data.index,
            colorscale=[
                [0.00, "#FBF5F7"],
                [0.20, "#F0D9E3"],
                [0.45, "#D7A5BB"],
                [0.70, "#AD667F"],
                [1.00, "#493A78"]
            ],
            colorbar=dict(
                title="Order<br>intensity",
                tickvals=[
                    0,
                    10,
                    20,
                    30,
                    40
                ],
                ticktext=[
                    "0",
                    "100",
                    "400",
                    "900",
                    "1600"
                ]
            ),
            text=heatmap_data.values,
            texttemplate="%{text}",
            textfont=dict(
                size=10,
                color=C["text"]
            ),
            xgap=3,
            ygap=5,
            hovertemplate=(
                "City: %{y}<br>"
                "Hour: %{x}<br>"
                "Orders: %{text}<extra></extra>"
            )
        )
    )

    fig.update_layout(
        xaxis_title="Hour of Day (IST)",
        yaxis_title="City"
    )

    fig.update_xaxes(
        tickangle=-45,
        tickfont=dict(size=10)
    )

    fig.update_yaxes(
        autorange="reversed"
    )

    st.plotly_chart(
        style_chart(fig, 350),
        use_container_width=True
    )

    st.caption(
        "Each cell displays its actual order count. Colour intensity "
        "uses a square-root scale to make smaller differences visible. "
        "Hover over a cell for its exact value."
    )


# =========================================================
# TAB 3: PROFITABILITY
# =========================================================

with tabs[2]:

    show_section(
        "03 / UNIT ECONOMICS",
        "Profitability & Contribution Margin"
    )

    if margin_data is None:

        st.warning(
            "Profitability data could not be calculated. "
            "Please check cost_sheet.json, cost_rider_by_hour.csv "
            "and stores.csv, including their column names."
        )

    else:

        margin_filtered = margin_data[
            margin_data["order_id"].isin(
                filtered["order_id"]
            )
        ].copy()

        night_margin_data = margin_filtered[
            margin_filtered["hour_band"] == "Night"
        ]

        day_margin_data = margin_filtered[
            margin_filtered["hour_band"] == "Day"
        ]

        night_cm = (
            night_margin_data["contribution_margin"].mean()
            if not night_margin_data.empty else 0
        )

        day_cm = (
            day_margin_data["contribution_margin"].mean()
            if not day_margin_data.empty else 0
        )

        night_total_cm = (
            night_margin_data["contribution_margin"].sum()
        )

        day_total_cm = (
            day_margin_data["contribution_margin"].sum()
        )

        k1, k2, k3, k4 = st.columns(4)

        k1.metric(
            "Night CM / Order",
            money(night_cm)
        )

        k2.metric(
            "Day CM / Order",
            money(day_cm)
        )

        k3.metric(
            "Night Total CM",
            money(night_total_cm)
        )

        k4.metric(
            "Day Total CM",
            money(day_total_cm)
        )

        st.divider()

        show_section(
            "COST STRUCTURE",
            "How Night Revenue Becomes Contribution Margin"
        )

        if not night_margin_data.empty:

            components = [
                night_margin_data["net_revenue"].mean(),
                -night_margin_data["rider_cost"].mean(),
                -night_margin_data["packaging_cost"].mean(),
                -night_margin_data["night_store_cost"].mean()
            ]

            labels = [
                "Net Revenue",
                "Rider Cost",
                "Packaging",
                "Night Store Cost"
            ]

            fig = go.Figure(
                go.Waterfall(
                    name="Night Margin",
                    orientation="v",
                    measure=[
                        "absolute",
                        "relative",
                        "relative",
                        "total"
                    ],
                    x=labels,
                    y=components,
                    text=[
                        money(v)
                        for v in components
                    ],
                    textposition="outside",
                    connector={
                        "line": {
                            "color": C["border"]
                        }
                    },
                    increasing={
                        "marker": {
                            "color": C["olive"]
                        }
                    },
                    decreasing={
                        "marker": {
                            "color": C["coral"]
                        }
                    },
                    totals={
                        "marker": {
                            "color": C["rose"]
                        }
                    }
                )
            )

            fig.update_layout(
                yaxis_title="Contribution per Order (₹)"
            )

            st.plotly_chart(
                style_chart(fig, 420),
                use_container_width=True
            )

        st.divider()

        show_section(
            "CITY PROFITABILITY",
            "City-wise Night Order Share & Contribution Margin"
        )

        city_night = (
            margin_filtered[
                margin_filtered["hour_band"] == "Night"
            ]
            .groupby("city_clean")
            .agg(
                night_orders=("order_id", "count"),
                night_cm=(
                    "contribution_margin",
                    "mean"
                ),
                total_night_cm=(
                    "contribution_margin",
                    "sum"
                )
            )
            .reset_index()
        )

        if not city_night.empty:

            left, right = st.columns([0.9, 1.3])

            with left:

                show_section(
                    "NIGHT DEMAND SHARE",
                    "Order Distribution by City"
                )

                fig = px.pie(
                    city_night,
                    names="city_clean",
                    values="night_orders",
                    hole=0.60,
                    color="city_clean",
                    color_discrete_sequence=[
                        C["rose"],
                        C["olive"],
                        C["plum"],
                        C["coral"]
                    ]
                )

                fig.update_traces(
                    textposition="outside",
                    textinfo="label+percent",
                    marker=dict(
                        line=dict(
                            color="white",
                            width=3
                        )
                    ),
                    hovertemplate=(
                        "City: %{label}<br>"
                        "Night orders: %{value:,}<br>"
                        "Share: %{percent}<extra></extra>"
                    )
                )

                st.plotly_chart(
                    style_chart(fig, 370),
                    use_container_width=True
                )

            with right:

                show_section(
                    "UNIT ECONOMICS",
                    "Contribution Margin per Night Order"
                )

                city_night = city_night.sort_values(
                    "night_cm",
                    ascending=True
                )

                fig = px.bar(
                    city_night,
                    x="night_cm",
                    y="city_clean",
                    orientation="h",
                    color="night_cm",
                    color_continuous_scale=[
                        C["coral"],
                        C["pink"],
                        C["olive"]
                    ],
                    text_auto=".2f",
                    labels={
                        "night_cm": "CM per Order (₹)",
                        "city_clean": "City"
                    },
                    hover_data={
                        "night_orders": True,
                        "total_night_cm": ":,.2f"
                    }
                )

                fig.add_vline(
                    x=0,
                    line_dash="dash",
                    line_color=C["muted"]
                )

                fig.update_layout(
                    coloraxis_showscale=False
                )

                st.plotly_chart(
                    style_chart(fig, 370),
                    use_container_width=True
                )

            st.caption(
                "The donut shows each city's share of night orders. "
                "The horizontal bars show actual contribution margin "
                "per night order, including negative values."
            )

            st.dataframe(
                city_night.rename(
                    columns={
                        "city_clean": "City",
                        "night_orders": "Night Orders",
                        "night_cm": "CM / Order (₹)",
                        "total_night_cm": "Total Night CM (₹)"
                    }
                ).style.format({
                    "CM / Order (₹)": "₹{:.2f}",
                    "Total Night CM (₹)": "₹{:,.2f}"
                }),
                use_container_width=True,
                hide_index=True
            )


# =========================================================
# TAB 4: CUSTOMER & EXPERIMENT
# =========================================================

with tabs[3]:

    show_section(
        "04 / CUSTOMER BEHAVIOUR",
        "Customer & Experiment Intelligence"
    )

    customer_night = (
        filtered[
            filtered["hour_band"] == "Night"
        ]
        .groupby("customer_id")
        .size()
        .reset_index(name="night_orders")
    )

    repeat_customers = (
        customer_night["night_orders"] >= 2
    ).sum()

    night_customers = len(customer_night)

    repeat_rate = (
        safe_ratio(
            repeat_customers,
            night_customers
        ) * 100
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Night Customers",
        f"{night_customers:,}"
    )

    c2.metric(
        "Repeat Night Customers",
        f"{repeat_customers:,}"
    )

    c3.metric(
        "Night Repeat Rate",
        percentage(repeat_rate)
    )

    st.divider()

    show_section(
        "CUSTOMER FREQUENCY",
        "Distribution of Night Orders per Customer"
    )

    if not customer_night.empty:

        # Group the frequency into distinct categories.
        # This avoids similar-looking adjacent bar colours.

        customer_night["frequency_group"] = (
            customer_night["night_orders"]
            .clip(upper=5)
            .astype(int)
            .astype(str)
        )

        customer_night["frequency_group"] = (
            customer_night["frequency_group"]
            .replace({"5": "5+"})
        )

        frequency = (
            customer_night.groupby(
                "frequency_group"
            )
            .size()
            .reindex(
                ["1", "2", "3", "4", "5+"],
                fill_value=0
            )
            .reset_index(name="customers")
        )

        frequency["frequency_group"] = pd.Categorical(
            frequency["frequency_group"],
            categories=["1", "2", "3", "4", "5+"],
            ordered=True
        )

        frequency = frequency.sort_values(
            "frequency_group"
        )

        frequency_colors = {
            "1": "#AD667F",
            "2": "#B3C49A",
            "3": "#F5928C",
            "4": "#493A78",
            "5+": "#8C7CB5"
        }

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=frequency["frequency_group"].astype(str),
                y=frequency["customers"],
                marker_color=[
                    frequency_colors[str(x)]
                    for x in frequency["frequency_group"]
                ],
                marker_line=dict(
                    color="white",
                    width=1.5
                ),
                text=frequency["customers"],
                textposition="outside",
                hovertemplate=(
                    "%{x} night orders<br>"
                    "Customers: %{y:,}<extra></extra>"
                )
            )
        )

        fig.update_layout(
            xaxis_title="Night Orders per Customer",
            yaxis_title="Number of Customers",
            showlegend=False
        )

        st.plotly_chart(
            style_chart(fig, 350),
            use_container_width=True
        )

        st.caption(
            "The 5+ category combines customers with five or more "
            "night orders. Each category has a distinct colour."
        )

    st.divider()

    show_section(
        "PROMOTION EFFECTIVENESS",
        "Free Delivery vs Control"
    )

    if experiment_data is None:

        st.warning(
            "Experiment comparison is unavailable. "
            "Check experiment_assignment.csv and its customer/group columns."
        )

    else:

        experiment_summary = (
            experiment_data.groupby(
                "experiment_group"
            )
            .agg(
                assigned_users=(
                    "customer_id",
                    "nunique"
                ),
                customers_with_orders=(
                    "converted",
                    "sum"
                ),
                night_orders=(
                    "night_orders",
                    "sum"
                ),
                night_gmv=(
                    "night_gmv",
                    "sum"
                )
            )
            .reset_index()
        )

        experiment_summary["orders_per_user"] = (
            experiment_summary["night_orders"]
            / experiment_summary["assigned_users"]
        )

        experiment_summary["conversion_rate"] = (
            experiment_summary["customers_with_orders"]
            / experiment_summary["assigned_users"] * 100
        )

        experiment_summary["aov"] = (
            experiment_summary["night_gmv"]
            / experiment_summary["night_orders"].replace(
                0,
                np.nan
            )
        )

        st.dataframe(
            experiment_summary.rename(
                columns={
                    "experiment_group": "Experiment Group",
                    "assigned_users": "Assigned Users",
                    "customers_with_orders": "Converted Customers",
                    "night_orders": "Night Orders",
                    "orders_per_user": "Orders / Assigned User",
                    "conversion_rate": "Conversion Rate (%)",
                    "aov": "Night AOV (₹)"
                }
            ).style.format({
                "Orders / Assigned User": "{:.3f}",
                "Conversion Rate (%)": "{:.2f}%",
                "Night AOV (₹)": "₹{:.2f}"
            }),
            use_container_width=True,
            hide_index=True
        )

        left, right = st.columns(2)

        with left:

            fig = px.bar(
                experiment_summary,
                x="experiment_group",
                y="orders_per_user",
                color="experiment_group",
                color_discrete_map={
                    "control": C["olive"],
                    "free_delivery": C["rose"]
                },
                text_auto=".3f",
                labels={
                    "experiment_group": "Group",
                    "orders_per_user": (
                        "Night Orders per Assigned User"
                    )
                }
            )

            st.plotly_chart(
                style_chart(fig, 340),
                use_container_width=True
            )

        with right:

            fig = px.bar(
                experiment_summary,
                x="experiment_group",
                y="conversion_rate",
                color="experiment_group",
                color_discrete_map={
                    "control": C["olive"],
                    "free_delivery": C["rose"]
                },
                text_auto=".2f",
                labels={
                    "experiment_group": "Group",
                    "conversion_rate": "Conversion Rate (%)"
                }
            )

            st.plotly_chart(
                style_chart(fig, 340),
                use_container_width=True
            )

        st.markdown(
            """
            <div class="insight">
                <b>Interpretation</b><br>
                More orders per assigned customer do not automatically
                mean the promotion is profitable. Compare frequency,
                conversion, AOV and contribution margin before making
                a rollout decision.
            </div>
            """,
            unsafe_allow_html=True
        )

        if margin_data is not None:

            group_col = find_column(
                experiment,
                [
                    "experiment_group",
                    "group",
                    "variant"
                ]
            )

            customer_col = find_column(
                experiment,
                ["customer_id"]
            )

            if group_col and customer_col:

                assignment_for_margin = (
                    experiment[
                        [customer_col, group_col]
                    ]
                    .drop_duplicates(subset=[customer_col])
                    .rename(
                        columns={
                            customer_col: "customer_id",
                            group_col: "experiment_group"
                        }
                    )
                )

                exp_margin = margin_data[
                    margin_data["hour_band"] == "Night"
                ][[
                    "customer_id",
                    "contribution_margin"
                ]].merge(
                    assignment_for_margin,
                    on="customer_id",
                    how="inner"
                )

                exp_margin_summary = (
                    exp_margin.groupby(
                        "experiment_group"
                    )["contribution_margin"]
                    .mean()
                    .reset_index()
                )

                exp_margin_summary.columns = [
                    "Experiment Group",
                    "Average CM per Night Order (₹)"
                ]

                st.markdown(
                    "**Contribution Margin by Experiment Group**"
                )

                fig = px.bar(
                    exp_margin_summary,
                    x="Experiment Group",
                    y="Average CM per Night Order (₹)",
                    color="Experiment Group",
                    color_discrete_map={
                        "control": C["olive"],
                        "free_delivery": C["rose"]
                    }
                )

                st.plotly_chart(
                    style_chart(fig, 320),
                    use_container_width=True
                )


# =========================================================
# TAB 5: OPERATIONS
# =========================================================

with tabs[4]:

    show_section(
        "05 / DELIVERY OPERATIONS",
        "Operational Performance"
    )

    if (
        "delivered_minutes" not in filtered.columns
        or "promised_minutes" not in filtered.columns
    ):

        st.warning(
            "Delivery time columns are not available in the dataset."
        )

    else:

        delivery = filtered.dropna(
            subset=[
                "delivered_minutes",
                "promised_minutes"
            ]
        ).copy()

        delivery["on_time"] = (
            delivery["delivered_minutes"]
            <= delivery["promised_minutes"]
        )

        delivery["delay_minutes"] = (
            delivery["delivered_minutes"]
            - delivery["promised_minutes"]
        )

        night_delivery = delivery[
            delivery["hour_band"] == "Night"
        ]

        day_delivery = delivery[
            delivery["hour_band"] == "Day"
        ]

        night_ontime = (
            night_delivery["on_time"].mean() * 100
            if not night_delivery.empty else 0
        )

        day_ontime = (
            day_delivery["on_time"].mean() * 100
            if not day_delivery.empty else 0
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Night On-time Rate",
            percentage(night_ontime),
            f"{night_ontime - day_ontime:+.2f} pp vs Day"
        )

        c2.metric(
            "Day On-time Rate",
            percentage(day_ontime)
        )

        c3.metric(
            "Average Delivery Time",
            f"{delivery['delivered_minutes'].mean():.1f} min"
        )

        st.divider()

        show_section(
            "DELIVERY RELIABILITY",
            "Delivery Time Distribution"
        )

        # Box plot replaces the violin chart.
        # It displays median, quartiles and outliers.

        fig = px.box(
            delivery,
            x="hour_band",
            y="delivered_minutes",
            color="hour_band",
            points="outliers",
            color_discrete_map={
                "Night": C["rose"],
                "Day": C["olive"]
            },
            labels={
                "hour_band": "Hour Band",
                "delivered_minutes": "Delivery Time (Minutes)"
            }
        )

        fig.update_traces(
            marker=dict(
                size=4,
                opacity=0.45
            ),
            line=dict(width=2),
            fillcolor=None
        )

        st.plotly_chart(
            style_chart(fig, 410),
            use_container_width=True
        )

        st.caption(
            "The centre line represents the median delivery time. "
            "The box represents the middle 50% of delivery times. "
            "Individual points outside the whiskers indicate outliers."
        )

        st.divider()

        show_section(
            "SERVICE LEVEL",
            "On-time Delivery by City"
        )

        city_ontime = (
            delivery.groupby(
                ["city_clean", "hour_band"]
            )["on_time"]
            .mean()
            .reset_index()
        )

        city_ontime["on_time"] *= 100

        fig = px.bar(
            city_ontime,
            x="city_clean",
            y="on_time",
            color="hour_band",
            barmode="group",
            color_discrete_map={
                "Night": C["rose"],
                "Day": C["olive"]
            },
            labels={
                "city_clean": "City",
                "on_time": "On-time Delivery (%)",
                "hour_band": "Hour Band"
            }
        )

        fig.update_yaxes(
            ticksuffix="%",
            rangemode="tozero"
        )

        st.plotly_chart(
            style_chart(fig, 390),
            use_container_width=True
        )


# =========================================================
# 12. FOOTER
# =========================================================

st.divider()


st.markdown(
"""
<div style="text-align:center; padding:12px 0 22px 0;">
<div style="font-weight:700; color:#493A78;">
ZIP P T O · NIGHT OWL INTELLIGENCE
</div>
<div class="small-note">
Business analytics dashboard · Data-driven decision support
</div>
</div>
""",
unsafe_allow_html=True
)
