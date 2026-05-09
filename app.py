# app.py
# ---------------------------------------------------------
# PERSONAL EXPENSE TRACKER - ADVANCED NEON DASHBOARD
# ---------------------------------------------------------
# RUN:
# streamlit run app.py
# ---------------------------------------------------------

# -*- coding: utf-8 -*-

import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------

st.set_page_config(
    page_title="Expense Tracker Dashboard",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown("""
<style>

/* --------------------------------------------------
MAIN BACKGROUND
-------------------------------------------------- */

.stApp {
    background: linear-gradient(135deg, #040816, #071126);
    color: white;
    overflow-x: hidden;
}

/* --------------------------------------------------
SIDEBAR
-------------------------------------------------- */

section[data-testid="stSidebar"] {
    background: rgba(5, 10, 25, 0.98);
    border-right: 1px solid rgba(0,245,255,0.2);
    box-shadow: 0px 0px 20px rgba(0,245,255,0.15);
}

/* Sidebar Text */
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* --------------------------------------------------
SIDEBAR MENU
-------------------------------------------------- */

div[role="radiogroup"] > label {
    background: rgba(0,245,255,0.05);
    border: 1px solid rgba(0,245,255,0.08);
    padding: 12px;
    border-radius: 14px;
    margin-bottom: 10px;
    transition: 0.3s ease;
    cursor: pointer;
}

div[role="radiogroup"] > label:hover {
    background: rgba(0,245,255,0.12);
    transform: translateX(8px);
    box-shadow: 0px 0px 15px rgba(0,245,255,0.25);
}

/* --------------------------------------------------
CARDS
-------------------------------------------------- */

.metric-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(0,245,255,0.15);
    padding: 20px;
    border-radius: 18px;
    backdrop-filter: blur(14px);
    box-shadow: 0px 0px 20px rgba(0,245,255,0.10);
    transition: 0.35s ease;
    animation: fadeIn 0.8s ease;
}

.metric-card:hover {
    transform: translateY(-8px);
    box-shadow: 0px 0px 25px rgba(0,245,255,0.35);
}

/* --------------------------------------------------
HEADINGS
-------------------------------------------------- */

h1, h2, h3 {
    color: #00f5ff;
}

/* --------------------------------------------------
TABLES
-------------------------------------------------- */

[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
    border: 1px solid rgba(0,245,255,0.12);
}

/* --------------------------------------------------
ANIMATIONS
-------------------------------------------------- */

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(15px);
    }

    to {
        opacity: 1;
        transform: translateY(0px);
    }
}

/* --------------------------------------------------
SCROLLBAR
-------------------------------------------------- */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #00f5ff;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# SYNTHETIC DATASET
# ---------------------------------------------------------

np.random.seed(42)

dates = pd.date_range("2026-01-01", periods=180)

categories = [
    "Education",
    "Shopping",
    "Bills",
    "Entertainment",
    "Groceries",
    "Health",
    "Personal Care",
    "Food & Dining"
]

payment_methods = [
    "Wallet",
    "Debit Card",
    "UPI",
    "Cash",
    "Net Banking"
]

df = pd.DataFrame({
    "Date": np.random.choice(dates, 700),

    "Category": np.random.choice(categories, 700),

    "Amount": np.random.randint(100, 7000, 700),

    "Payment Method": np.random.choice(payment_methods, 700),

    "Description": np.random.choice([
        "Restaurant",
        "Movie",
        "Recharge",
        "Electricity Bill",
        "Medicine",
        "College Fees",
        "Shopping"
    ], 700)
})

# ---------------------------------------------------------
# DATA CLEANING
# ---------------------------------------------------------

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.strftime("%b")

df["Day"] = df["Date"].dt.day_name()

# ---------------------------------------------------------
# KPI CALCULATIONS
# ---------------------------------------------------------

total_expense = df["Amount"].sum()

avg_daily = round(
    df.groupby("Date")["Amount"].sum().mean(),
    2
)

budget = 800000

budget_left = budget - total_expense

transactions = len(df)

highest_category = (
    df.groupby("Category")["Amount"]
    .sum()
    .idxmax()
)

usage_percent = round(
    (total_expense / budget) * 100,
    2
)

# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

st.sidebar.markdown("""
# 💠 EXPENSE TRACKER
### Smart Financial Analytics
""")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "💳 Payment Analytics",
        "📊 Budget Usage",
        "📈 Monthly Trends",
        "🔥 Spending Heatmap",
        "🧾 Expense Details",
        "🧠 Insights",
        "⚙ Settings"
    ]
)

st.sidebar.markdown("---")

st.sidebar.metric(
    "💰 Total Spending",
    f"₹ {total_expense:,.0f}"
)

st.sidebar.metric(
    "💹 Budget Left",
    f"₹ {budget_left:,.0f}"
)

st.sidebar.metric(
    "🛒 Transactions",
    transactions
)

st.sidebar.markdown("---")

st.sidebar.markdown(f"""
<div style="
background: rgba(0,245,255,0.08);
padding:18px;
border-radius:18px;
border:1px solid rgba(0,245,255,0.15);
text-align:center;
box-shadow:0px 0px 15px rgba(0,245,255,0.15);
">

<h3 style="color:#00f5ff;">
Budget Usage
</h3>

<h1 style="color:white;">
{usage_percent}%
</h1>

<p style="color:#cccccc;">
Financial Health Indicator
</p>

</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# MAIN HEADER
# ---------------------------------------------------------

st.title("💰 PERSONAL EXPENSE TRACKER DASHBOARD")

st.markdown("""
<div style="
padding:18px;
border-radius:18px;
background: rgba(0,245,255,0.05);
border:1px solid rgba(0,245,255,0.15);
box-shadow:0px 0px 18px rgba(0,245,255,0.08);
">

<h2 style="color:#00f5ff;">
🚀 AI-Powered Personal Finance Dashboard
</h2>

<p style="color:#cccccc;font-size:16px;">
Track expenses, monitor spending patterns,
analyze payment methods, and optimize budgeting.
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------------------------------------------------
# DASHBOARD
# ---------------------------------------------------------

if menu == "🏠 Dashboard":

    col1, col2, col3, col4, col5 = st.columns(5)

    metrics = [
        ("Total Expenses", f"₹ {total_expense:,.0f}"),
        ("Total Budget", f"₹ {budget:,.0f}"),
        ("Budget Left", f"₹ {budget_left:,.0f}"),
        ("Transactions", transactions),
        ("Avg Daily Spend", f"₹ {avg_daily:,.0f}")
    ]

    cols = [col1, col2, col3, col4, col5]

    for col, metric in zip(cols, metrics):

        with col:

            st.markdown(f"""
            <div class="metric-card">
            <h4>{metric[0]}</h4>
            <h2>{metric[1]}</h2>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    # PAYMENT SPLIT

    with c1:

        st.subheader("💳 Payment Split")

        payment_split = (
            df.groupby("Payment Method")["Amount"]
            .sum()
            .reset_index()
        )

        fig1 = px.pie(
            payment_split,
            names="Payment Method",
            values="Amount",
            hole=0.55,
            color_discrete_sequence=[
                "#00f5ff",
                "#7d5fff",
                "#ff4d6d",
                "#ffaa00",
                "#00ff99"
            ]
        )

        fig1.update_layout(
            paper_bgcolor="#071126",
            plot_bgcolor="#071126",
            font_color="white"
        )

        st.plotly_chart(fig1, use_container_width=True)

    # AMOUNT BY METHOD

    with c2:

        st.subheader("📊 Amount By Method")

        fig2 = px.bar(
            payment_split,
            x="Payment Method",
            y="Amount",
            color="Payment Method",
            color_discrete_sequence=[
                "#00f5ff",
                "#7d5fff",
                "#ff4d6d",
                "#ffaa00",
                "#00ff99"
            ]
        )

        fig2.update_layout(
            paper_bgcolor="#071126",
            plot_bgcolor="#071126",
            font_color="white"
        )

        st.plotly_chart(fig2, use_container_width=True)

    # BUDGET USAGE

    with c3:

        st.subheader("🎯 Budget Usage")

        category_sum = (
            df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        fig3 = px.pie(
            category_sum,
            names="Category",
            values="Amount",
            hole=0.5,
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        fig3.update_layout(
            paper_bgcolor="#071126",
            plot_bgcolor="#071126",
            font_color="white"
        )

        st.plotly_chart(fig3, use_container_width=True)

# ---------------------------------------------------------
# PAYMENT ANALYTICS
# ---------------------------------------------------------

elif menu == "💳 Payment Analytics":

    st.subheader("💳 Payment Method Analytics")

    payment = (
        df.groupby("Payment Method")["Amount"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        payment,
        x="Payment Method",
        y="Amount",
        color="Payment Method",
        text_auto=True,
        color_discrete_sequence=px.colors.qualitative.Bold
    )

    fig.update_layout(
        paper_bgcolor="#071126",
        plot_bgcolor="#071126",
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# BUDGET USAGE
# ---------------------------------------------------------

elif menu == "📊 Budget Usage":

    st.subheader("📊 Budget Usage Per Category")

    category = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        category,
        x="Category",
        y="Amount",
        color="Category",
        text_auto=True,
        color_discrete_sequence=px.colors.qualitative.Bold
    )

    fig.update_layout(
        paper_bgcolor="#071126",
        plot_bgcolor="#071126",
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# MONTHLY TRENDS
# ---------------------------------------------------------

elif menu == "📈 Monthly Trends":

    st.subheader("📈 Monthly Spending Trends")

    monthly = (
        df.groupby("Month")["Amount"]
        .sum()
        .reset_index()
    )

    colors = [
        "#ff004f" if value > monthly["Amount"].mean()
        else "#00f5ff"
        for value in monthly["Amount"]
    ]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=monthly["Month"],
        y=monthly["Amount"],
        marker_color=colors
    ))

    fig.update_layout(
        paper_bgcolor="#071126",
        plot_bgcolor="#071126",
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# HEATMAP
# ---------------------------------------------------------

elif menu == "🔥 Spending Heatmap":

    st.subheader("🔥 Spending Heatmap")

    heatmap_data = pd.pivot_table(
        df,
        values="Amount",
        index="Category",
        columns="Month",
        aggfunc=np.sum
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.heatmap(
        heatmap_data,
        cmap="coolwarm",
        annot=True,
        fmt=".0f"
    )

    fig.patch.set_facecolor("#071126")

    st.pyplot(fig)

# ---------------------------------------------------------
# EXPENSE DETAILS
# ---------------------------------------------------------

elif menu == "🧾 Expense Details":

    st.subheader("🧾 Expense Details")

    st.dataframe(
        df.sort_values(
            by="Date",
            ascending=False
        ),
        use_container_width=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("📋 Recent Expenses")

    recent = (
        df.sort_values(
            by="Date",
            ascending=False
        )
        .head(15)
    )

    st.table(recent)

# ---------------------------------------------------------
# INSIGHTS
# ---------------------------------------------------------

elif menu == "🧠 Insights":

    st.subheader("🧠 Spending Insights")

    st.info(f"""

    🔹 Total Spending: ₹ {total_expense:,.0f}

    🔹 Highest Spending Category: {highest_category}

    🔹 Average Daily Spending: ₹ {avg_daily:,.0f}

    🔹 Budget Remaining: ₹ {budget_left:,.0f}

    🔹 Most Used Payment Mode:
    {df['Payment Method'].mode()[0]}

    🔹 Overspending observed in:
    Shopping and Bills

    """)

    st.subheader("🚨 Financial Recommendations")

    st.success("""
    ✔ Reduce unnecessary shopping expenses

    ✔ Create monthly budget limits

    ✔ Monitor entertainment spending

    ✔ Use digital payments for tracking

    ✔ Analyze high-spending months carefully
    """)

# ---------------------------------------------------------
# SETTINGS
# ---------------------------------------------------------

elif menu == "⚙ Settings":

    st.subheader("⚙ Dashboard Settings")

    st.write("Theme: Neon Blue Dark")

    st.write("Currency: INR ₹")

    st.write("Analytics Mode: Advanced")

    st.write("Visualization Engine: Plotly + Seaborn")

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown("---")

st.markdown("""
<div style='text-align:center;color:#00f5ff;'>

Designed for Python • Data Analytics • Finance • Automation Portfolio

</div>
""", unsafe_allow_html=True)