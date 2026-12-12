

import streamlit as st
import pandas as pd
import altair as alt

# Page configuration
st.set_page_config(
    page_title="Sales Performance Dashboard",
    layout="wide"
)

# Dashboard title
st.title("Sales Performance Dashboard")
st.caption(
    "Analyze revenue, profit, product performance "
    "and regional sales trends."
)

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Data preparation
df["date"] = pd.to_datetime(df["date"])
df["revenue"] = df["quantity"] * df["unit_price"]
df["profit"] = df["quantity"] * (
    df["unit_price"] - df["unit_cost"]
)

# Dashboard filters
st.sidebar.header("Dashboard Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["region"].unique()),
    default=sorted(df["region"].unique())
)

selected_product = st.sidebar.multiselect(
    "Select Product",
    options=sorted(df["product"].unique()),
    default=sorted(df["product"].unique())
)

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(
        df["date"].min().date(),
        df["date"].max().date()
    ),
    min_value=df["date"].min().date(),
    max_value=df["date"].max().date()
)

# Check whether both dates are selected
date_range_complete = (
    isinstance(selected_dates, (tuple, list))
    and len(selected_dates) == 2
)

# Display reporting period
if date_range_complete:
    start_date, end_date = selected_dates

    st.caption(
        f"Reporting Period: "
        f"{start_date.strftime('%d %b %Y')} to "
        f"{end_date.strftime('%d %b %Y')}"
    )

# Apply filters
filtered_df = df[
    (df["region"].isin(selected_region)) &
    (df["product"].isin(selected_product))
].copy()

if date_range_complete:
    filtered_df = filtered_df[
        (filtered_df["date"].dt.date >= start_date) &
        (filtered_df["date"].dt.date <= end_date)
    ]
else:
    filtered_df = filtered_df.iloc[0:0]

# Calculate business overview
total_revenue = filtered_df["revenue"].sum()
total_profit = filtered_df["profit"].sum()
total_orders = filtered_df["order_id"].nunique()
total_units = filtered_df["quantity"].sum()

# Business Overview
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Revenue",
        f"₹{total_revenue:,.0f}",
        border=True
    )

with col2:
    st.metric(
        "Total Profit",
        f"₹{total_profit:,.0f}",
        border=True
    )

with col3:
    st.metric(
        "Total Orders",
        total_orders,
        border=True
    )

with col4:
    st.metric(
        "Units Sold",
        int(total_units),
        border=True
    )

# Check filtered data
has_data = not filtered_df.empty

if not date_range_complete:
    st.warning("Please select both a start date and an end date.")
elif not has_data:
    st.warning("No sales data available for the selected filters.")

# Business Insights
st.subheader("Business Insights")

if has_data:

    best_selling_product = (
        filtered_df.groupby("product")["quantity"]
        .sum()
        .idxmax()
    )

    highest_revenue_product = (
        filtered_df.groupby("product")["revenue"]
        .sum()
        .idxmax()
    )

    most_profitable_region = (
        filtered_df.groupby("region")["profit"]
        .sum()
        .idxmax()
    )

    profit_margin = (
        total_profit / total_revenue * 100
        if total_revenue > 0 else 0
    )

    insight1, insight2, insight3, insight4 = st.columns(4)

    with insight1:
        st.metric(
            "Best-Selling Product",
            best_selling_product,
            border=True
        )

    with insight2:
        st.metric(
            "Highest Revenue Product",
            highest_revenue_product,
            border=True
        )

    with insight3:
        st.metric(
            "Most Profitable Region",
            most_profitable_region,
            border=True
        )

    with insight4:
        st.metric(
            "Profit Margin",
            f"{profit_margin:.2f}%",
            border=True
        )

# Executive Summary
st.subheader("Executive Summary")

if has_data:

    st.info(
        f"""
        **Sales Performance**

        - Total revenue: ₹{total_revenue:,.0f}
        - Total profit: ₹{total_profit:,.0f}
        - Best-selling product: {best_selling_product}
        - Highest revenue product: {highest_revenue_product}
        - Most profitable region: {most_profitable_region}
        - Profit margin: {profit_margin:.2f}%
        """
    )

# Sales Dataset
st.subheader("Sales Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# Download Sales Report
csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Sales Report",
    data=csv_data,
    file_name="sales_report.csv",
    mime="text/csv"
)

# Sales Analytics
st.subheader("Sales Analytics")

if has_data:

    # First row of charts
    col1, col2 = st.columns(2, gap="large")

    # Revenue by Product
    with col1:
        st.markdown("**Revenue by Product**")

        product_revenue = (
            filtered_df.groupby("product")["revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(
            product_revenue,
            color="#2563EB",
            height=300
        )

    # Monthly Revenue
    with col2:
        st.markdown("**Monthly Revenue**")

        monthly_revenue_df = (
            filtered_df.assign(
                month_start=(
                    filtered_df["date"]
                    .dt.to_period("M")
                    .dt.to_timestamp()
                )
            )
            .groupby("month_start")["revenue"]
            .sum()
            .reset_index()
        )

        monthly_revenue_df["Month"] = (
            monthly_revenue_df["month_start"]
            .dt.strftime("%b %Y")
        )

        month_order = monthly_revenue_df["Month"].tolist()

        monthly_chart = alt.Chart(
            monthly_revenue_df
        ).mark_bar(
            color="#2563EB",
            cornerRadiusTopLeft=5,
            cornerRadiusTopRight=5
        ).encode(
            x=alt.X(
                "Month:N",
                sort=month_order,
                title=None
            ),
            y=alt.Y(
                "revenue:Q",
                title="Revenue (₹)",
                scale=alt.Scale(zero=True)
            ),
            tooltip=[
                alt.Tooltip("Month:N"),
                alt.Tooltip("revenue:Q", title="Revenue", format=",.0f")
            ]
        ).properties(height=300)

        st.altair_chart(
            monthly_chart,
            use_container_width=True
        )

    # Second row of charts
    col3, col4 = st.columns(2, gap="large")

    # Profit by Region
    with col3:
        st.markdown("**Profit by Region**")

        region_profit = (
            filtered_df.groupby("region")["profit"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(
            region_profit,
            color="#2563EB",
            height=300
        )

    # Quantity Sold by Product
    with col4:
        st.markdown("**Quantity Sold by Product**")

        product_quantity = (
            filtered_df.groupby("product")["quantity"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(
            product_quantity,
            color="#2563EB",
            height=300
        )

else:
    st.info("Sales charts will appear when matching data is available.")

# Dashboard Footer
st.divider()

st.caption(
    "Sales Performance Dashboard | Developed using Python, "
    "Pandas, Streamlit and Altair"
)





