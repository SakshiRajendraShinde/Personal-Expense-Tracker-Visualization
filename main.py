# main.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Create folders
folders = ["data", "outputs", "reports", "images"]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

# -------------------------------
# STEP 1: CREATE SYNTHETIC DATASET
# -------------------------------

expense_data = {
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10"
    ],

    "Category": [
        "Food", "Transport", "Shopping",
        "Bills", "Entertainment", "Food",
        "Travel", "Bills", "Food", "Shopping"
    ],

    "Amount": [
        250, 120, 1500,
        2200, 700, 300,
        5000, 1800, 450, 2000
    ],

    "Payment_Method": [
        "UPI", "Cash", "Credit Card",
        "UPI", "Debit Card", "Cash",
        "Credit Card", "UPI", "Cash", "Debit Card"
    ],

    "Description": [
        "Lunch",
        "Bus Fare",
        "Clothes",
        "Electricity Bill",
        "Movie",
        "Dinner",
        "Weekend Trip",
        "Internet Bill",
        "Breakfast",
        "Shoes"
    ]
}

df = pd.DataFrame(expense_data)

# Save dataset
df.to_csv("data/expenses.csv", index=False)

print("Expense dataset created successfully!")

# -------------------------------
# STEP 2: LOAD DATA
# -------------------------------

df = pd.read_csv("data/expenses.csv")

print("\nLoaded Expense Data:")
print(df.head())

# -------------------------------
# STEP 3: DATA CLEANING
# -------------------------------

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicates
df.drop_duplicates(inplace=True)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------------
# STEP 4: FEATURE ENGINEERING
# -------------------------------

df["Month"] = df["Date"].dt.month_name()

# -------------------------------
# STEP 5: CATEGORY-WISE ANALYSIS
# -------------------------------

category_analysis = df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Spending:")
print(category_analysis)

# Highest spending category
highest_category = category_analysis.idxmax()

print(f"\nHighest Spending Category: {highest_category}")

# -------------------------------
# STEP 6: MONTHLY ANALYSIS
# -------------------------------

monthly_analysis = df.groupby("Month")["Amount"].sum()

print("\nMonthly Spending:")
print(monthly_analysis)

# -------------------------------
# STEP 7: PAYMENT METHOD ANALYSIS
# -------------------------------

payment_analysis = df.groupby("Payment_Method")["Amount"].sum()

print("\nPayment Method Analysis:")
print(payment_analysis)

# -------------------------------
# STEP 8: DAILY SPENDING
# -------------------------------

daily_spending = df.groupby("Date")["Amount"].sum()

average_daily_spending = daily_spending.mean()

print(f"\nAverage Daily Spending: ₹{average_daily_spending:.2f}")

# -------------------------------
# STEP 9: VISUALIZATIONS
# -------------------------------

sns.set(style="whitegrid")

# Category-wise Bar Chart
plt.figure(figsize=(8, 5))
category_analysis.plot(kind="bar")
plt.title("Category-wise Spending")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("images/category_spending.png")
plt.close()

# Monthly Spending Line Chart
plt.figure(figsize=(8, 5))
monthly_analysis.plot(kind="line", marker="o")
plt.title("Monthly Spending Trend")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("images/monthly_trend.png")
plt.close()

# Payment Method Pie Chart
plt.figure(figsize=(7, 7))
payment_analysis.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Usage")
plt.ylabel("")
plt.tight_layout()
plt.savefig("images/payment_method.png")
plt.close()

# Daily Spending Trend
plt.figure(figsize=(10, 5))
daily_spending.plot(kind="line", marker="o")
plt.title("Daily Spending Trend")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("images/daily_spending.png")
plt.close()

print("\nCharts generated successfully!")

# -------------------------------
# STEP 10: REPORT GENERATION
# -------------------------------

report = f"""
PERSONAL EXPENSE TRACKER REPORT
--------------------------------

Total Spending: ₹{df['Amount'].sum()}

Highest Spending Category: {highest_category}

Average Daily Spending: ₹{average_daily_spending:.2f}

Category-wise Summary:
{category_analysis}

Payment Method Summary:
{payment_analysis}
"""

with open("reports/expense_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("\nReport generated successfully!")

print("\nProject Execution Completed!")