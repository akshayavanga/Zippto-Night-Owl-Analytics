import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Zippto | Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv("zippto_dashboard_data.csv.gz", compression="gzip")
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["week_start"] = pd.to_datetime(df["week_start"])
    return df

df = load_data()

st.title("🌙 Zippto — Night Owl Analytics")
st.caption("Business performance | Night vs Day | Experiment intelligence")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = st.sidebar.multiselect(
    "City",
    sorted(df["city"].dropna().unique()),
    default=sorted(df["city"].dropna().unique())
)

periods = st.sidebar.multiselect(
    "Period",
    ["Day", "Night"],
    default=["Day", "Night"]
)

groups = st.sidebar.multiselect(
    "Experiment Group",
    sorted(df["experiment_group"].dropna().unique()),
    default=sorted(df["experiment_group"].dropna().unique())
)

weeks = st.sidebar.multiselect(
    "Week",
    sorted(df["week_start"].dropna().unique()),
    default=sorted(df["week_start"].dropna().unique())
)

filtered = df[
    df["city"].isin(cities)
    & df["period"].isin(periods)
    & df["experiment_group"].isin(groups)
    & df["week_start"].isin(weeks)
].copy()

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# KPI calculations
total_orders = filtered["order_id"].nunique()
total_gmv = filtered["gmv"].sum()
aov = total_gmv / total_orders if total_orders else 0
margin = filtered["contribution_margin"].sum()
margin_per_order = margin / total_orders if total_orders else 0
on_time = filtered["on_time"].mean() * 100

night_customers = filtered.loc[
    filtered["period"] == "Night", "customer_id"
].nunique()

repeat_customers = filtered.loc[
    (filtered["period"] == "Night")
    & filtered["night_repeat_customer"],
    "customer_id"
].nunique()

repeat_rate = (
    repeat_customers / night_customers * 100
    if night_customers else 0
)

# KPI cards
st.subheader("Business Overview")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Delivered Orders", f"{total_orders:,}")
c2.metric("GMV", f"₹{total_gmv:,.0f}")
c3.metric("AOV", f"₹{aov:,.2f}")
c4.metric("Margin / Order", f"₹{margin_per_order:,.2f}")
c5.metric("On-time Delivery", f"{on_time:.2f}%")

st.metric("Night Repeat Customer Rate", f"{repeat_rate:.2f}%")

# City analysis
st.divider()
st.subheader("City Performance")

city_data = (
    filtered.groupby("city")
    .agg(
        orders=("order_id", "nunique"),
        gmv=("gmv", "sum"),
        margin=("contribution_margin", "sum")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        city_data, x="city", y="orders",
        title="Delivered Orders by City"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        city_data, x="city", y="margin",
        title="Contribution Margin by City"
    )
    st.plotly_chart(fig, use_container_width=True)

# Night vs Day
st.divider()
st.subheader("Night vs Day Performance")

period_data = (
    filtered.groupby("period")
    .agg(
        orders=("order_id", "nunique"),
        gmv=("gmv", "sum"),
        avg_margin=("contribution_margin", "mean"),
        on_time_rate=("on_time", "mean")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        period_data, x="period", y="orders",
        title="Orders: Day vs Night"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        period_data, x="period", y="avg_margin",
        title="Average Contribution Margin per Order"
    )
    st.plotly_chart(fig, use_container_width=True)

# Weekly trends
st.divider()
st.subheader("Weekly Demand Trend")

weekly_data = (
    filtered.groupby(["week_start", "period"])
    .agg(orders=("order_id", "nunique"))
    .reset_index()
)

fig = px.line(
    weekly_data, x="week_start", y="orders",
    color="period", markers=True,
    title="Weekly Delivered Orders"
)
st.plotly_chart(fig, use_container_width=True)

# Experiment performance
st.divider()
st.subheader("Experiment Performance")

experiment_data = (
    filtered.groupby("experiment_group")
    .agg(
        orders=("order_id", "nunique"),
        customers=("customer_id", "nunique"),
        gmv=("gmv", "sum"),
        margin=("contribution_margin", "sum")
    )
    .reset_index()
)

experiment_data["orders_per_customer"] = (
    experiment_data["orders"] / experiment_data["customers"]
)

fig = px.bar(
    experiment_data,
    x="experiment_group",
    y="orders_per_customer",
    color="experiment_group",
    title="Orders per Customer by Experiment Group"
)
st.plotly_chart(fig, use_container_width=True)

st.dataframe(experiment_data, use_container_width=True)

# Detailed data
st.divider()
st.subheader("Order-Level Drill Down")

st.dataframe(
    filtered[
        [
            "order_id", "city", "created_at", "period",
            "gmv", "contribution_margin",
            "delivered_minutes", "promised_minutes",
            "experiment_group"
        ]
    ].sort_values("created_at", ascending=False),
    use_container_width=True
)

st.caption("Zippto Night Owl Analytics | AccioJob India AI Open 2026")
