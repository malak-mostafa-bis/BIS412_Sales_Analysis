"""Sales analysis: KPIs + charts for the Egypt e-commerce dataset (2025)."""
import pandas as pd
import matplotlib.pyplot as plt

DATA = "data/egypt_ecommerce_sales_2025.csv"
OUT = "charts"

df = pd.read_csv(DATA, parse_dates=["Order Date"])
df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()

# ---------- KPIs ----------
total_sales = df["Sales (EGP)"].sum()
total_profit = df["Profit (EGP)"].sum()
orders = df["Order ID"].nunique()
print("=== KPIs ===")
print(f"Total Sales     : {total_sales:,.0f} EGP")
print(f"Total Profit    : {total_profit:,.0f} EGP")
print(f"Profit Margin   : {total_profit / total_sales:.1%}")
print(f"Orders          : {orders:,}")
print(f"Avg Order Value : {total_sales / orders:,.0f} EGP")
print(f"Avg Rating      : {df['Customer Rating'].mean():.2f} / 5")

plt.rcParams.update({"figure.dpi": 120, "axes.spines.top": False, "axes.spines.right": False})
BLUE = "#2a6fdb"

def save(name):
    plt.tight_layout()
    plt.savefig(f"{OUT}/{name}.png")
    plt.close()

# 1) Monthly sales trend
monthly = df.groupby("Month")["Sales (EGP)"].sum()
plt.figure(figsize=(9, 4))
plt.plot(monthly.index, monthly.values / 1000, marker="o", color=BLUE)
plt.title("Monthly Sales Trend (2025)")
plt.ylabel("Sales (thousand EGP)")
save("1_monthly_sales")

# 2) Sales & profit by category
cat = df.groupby("Category")[["Sales (EGP)", "Profit (EGP)"]].sum().sort_values("Sales (EGP)")
(cat / 1000).plot.barh(figsize=(8, 4), color=[BLUE, "#f08c2e"])
plt.title("Sales vs Profit by Category")
plt.xlabel("thousand EGP")
save("2_category_sales_profit")

# 3) Sales by city
city = df.groupby("Customer City")["Sales (EGP)"].sum().sort_values()
plt.figure(figsize=(8, 4))
plt.barh(city.index, city.values / 1000, color=BLUE)
plt.title("Sales by City")
plt.xlabel("thousand EGP")
save("3_sales_by_city")

# 4) Payment method share
pay = df["Payment Method"].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(pay.values, labels=pay.index, autopct="%1.0f%%", startangle=90,
        colors=[BLUE, "#f08c2e", "#3aa76d", "#8e6bd1"], wedgeprops={"width": 0.45})
plt.title("Orders by Payment Method")
save("4_payment_methods")

# 5) Delivery days vs rating
rate = df.groupby("Delivery Days")["Customer Rating"].mean()
plt.figure(figsize=(8, 4))
plt.bar(rate.index, rate.values, color=BLUE)
plt.ylim(1, 5)
plt.title("Average Rating by Delivery Days")
plt.xlabel("Delivery days")
plt.ylabel("Avg rating")
save("5_delivery_vs_rating")

print("\nCharts saved in", OUT)
