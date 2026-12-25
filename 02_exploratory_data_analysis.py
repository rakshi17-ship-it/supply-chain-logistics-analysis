import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    "cleaned_supply_chain.csv",
    parse_dates=["order_date", "shipping_date"]
)

print(df.shape)

# Q1. What are the overall business performance KPIs?
total_orders = df["order_id"].nunique()

total_customers = df["customer_id"].nunique()

total_quantity = df["order_item_quantity"].sum()

total_sales = df["order_item_total"].sum()

total_profit = df["order_profit_per_order"].sum()

print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Quantity:", total_quantity)
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
#--------------------------------------------------------------
# Q2. What is the overall shipping performance?

avg_actual_days = df["actual_shipping_days"].mean()

avg_scheduled_days = df["scheduled_shipping_days"].mean()

late_records = df[df["shipping_delay"] > 0]

avg_delay = late_records["shipping_delay"].mean()

print("Average Actual Shipping Days:", round(avg_actual_days, 2))

print("Average Scheduled Shipping Days:", round(avg_scheduled_days, 2))

print("Average Delay for Late Shipments:", round(avg_delay, 2))
#------------------------------------------------------------------------------
# Q3. What is the distribution of delivery statuses?
delivery_summary = df["delivery_status"].value_counts()

delivery_percentage = df["delivery_status"].value_counts(
    normalize=True
) * 100

delivery_report = pd.DataFrame({
    "Count": delivery_summary,
    "Percentage": delivery_percentage.round(2)
})

print(delivery_report)

# # Visualization 1: Delivery Status Distribution

delivery_summary = df["delivery_status"].value_counts()
plt.figure(figsize=(8, 6))

plt.pie(
    delivery_summary,
    labels=delivery_summary.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#EF4444", "#3B82F6", "#22C55E", "#94A3B8"],
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)

plt.title("Delivery Status Distribution", fontsize=16)

plt.tight_layout()

plt.show()

# Q4. Which shipping mode has the highest late delivery rate?

valid_deliveries = df[
    df["delivery_status"] != "Shipping canceled"
].copy()

shipping_analysis = valid_deliveries.groupby(
    "shipping_mode"
)["late_delivery_risk"].agg(["count", "sum", "mean"])

shipping_analysis.columns = [
    "Total Records",
    "Late Records",
    "Late Delivery Rate"
]

shipping_analysis["Late Delivery Rate"] = (
    shipping_analysis["Late Delivery Rate"] * 100
).round(2)

shipping_analysis = shipping_analysis.sort_values(
    "Late Delivery Rate", ascending=False
)

print(shipping_analysis)

# Visualization 2: Late Delivery Rate by Shipping Mode

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x="Late Delivery Rate",
    y=shipping_analysis.index,
    data=shipping_analysis,
    color="#0D9488"
)

ax.bar_label(ax.containers[0], fmt="%.1f%%", padding=5)

plt.title("Late Delivery Rate by Shipping Mode", fontsize=15)
plt.xlabel("Late Delivery Rate (%)")
plt.ylabel("Shipping Mode")
plt.xlim(0, 110)
plt.tight_layout()

plt.show()
##----------------------------------------------------------------------------------
# Q5. Which regions experience the highest late delivery rates?

region_analysis = valid_deliveries.groupby(
    "order_region"
).agg(
    total_records=("order_item_id", "count"),
    late_records=("late_delivery_risk", "sum"),
    avg_shipping_days=("actual_shipping_days", "mean")
)

region_analysis["late_delivery_rate"] = (
    region_analysis["late_records"] /
    region_analysis["total_records"] * 100
)

region_analysis = region_analysis.round(2)

region_analysis = region_analysis.sort_values(
    "late_delivery_rate", ascending=False
)

print(region_analysis.head(10))

# Visualization 3: Top 10 Regions by Late Delivery Rate

top_regions = region_analysis.head(10)

overall_late_rate = valid_deliveries["late_delivery_risk"].mean() * 100

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x="late_delivery_rate",
    y=top_regions.index,
    data=top_regions,
    color="#3B82F6"
)

ax.bar_label(ax.containers[0], fmt="%.1f%%", padding=4)

plt.axvline(
    overall_late_rate,
    color="red",
    linestyle="--",
    label="Overall Late Rate"
)

plt.title("Top 10 Regions by Late Delivery Rate")
plt.xlabel("Late Delivery Rate (%)")
plt.ylabel("Order Region")
plt.xlim(0, 110)
plt.legend()
plt.tight_layout()
plt.show()
#--------------------------------------------------------------------------------------
# Q6. How does shipping performance change over time?

monthly_analysis = valid_deliveries.groupby(
    "order_year_month"
).agg(
    avg_actual_days=("actual_shipping_days", "mean"),
    avg_scheduled_days=("scheduled_shipping_days", "mean"),
    late_delivery_rate=("late_delivery_risk", "mean"),
    total_orders=("order_id", "nunique")
).reset_index()

monthly_analysis["late_delivery_rate"] *= 100

monthly_analysis = monthly_analysis.sort_values(
    "order_year_month"
).round(2)

print(monthly_analysis)

# Visualization 4: Monthly Shipping Duration Comparison

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_analysis["order_year_month"],
    monthly_analysis["avg_actual_days"],
    color="#F97316",
    marker="o",
    label="Actual Shipping Days"
)

plt.plot(
    monthly_analysis["order_year_month"],
    monthly_analysis["avg_scheduled_days"],
    color="#0D9488",
    marker="o",
    label="Scheduled Shipping Days"
)

plt.title("Monthly Actual vs Scheduled Shipping Duration", fontsize=15)
plt.xlabel("Order Month")
plt.ylabel("Average Shipping Days")
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.show()
##-------------------------------------------------------------------------------
# Q7. Which product categories have the highest late delivery rates?

category_analysis = valid_deliveries.groupby(
    "category_name"
).agg(
    total_records=("order_item_id", "count"),
    late_records=("late_delivery_risk", "sum"),
    avg_shipping_days=("actual_shipping_days", "mean")
)

category_analysis["late_delivery_rate"] = (
    category_analysis["late_records"] /
    category_analysis["total_records"] * 100
)

category_analysis = category_analysis.round(2)

category_analysis = category_analysis.sort_values(
    "late_delivery_rate", ascending=False
)

print(category_analysis.head(10))

# Visualization 5: Product Category Priority Analysis

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=category_analysis,
    x="total_records",
    y="late_delivery_rate",
    size="late_records",
    sizes=(40, 400),
    color="#8B5CF6",
    alpha=0.7
)

plt.axhline(
    valid_deliveries["late_delivery_risk"].mean() * 100,
    color="red",
    linestyle="--",
    label="Overall Late Rate"
)

plt.title("Product Volume vs Late Delivery Rate", fontsize=15)
plt.xlabel("Total Order Items")
plt.ylabel("Late Delivery Rate (%)")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.show()
#-------------------------------------------------------------------------------
# Q8. Are shipping delays associated with lower profitability?

profit_analysis = valid_deliveries.groupby(
    "delivery_status"
).agg(
    total_records=("order_item_id", "count"),
    total_sales=("order_item_total", "sum"),
    total_profit=("order_profit_per_order", "sum"),
    avg_profit=("order_profit_per_order", "mean")
)

profit_analysis["profit_margin"] = (
    profit_analysis["total_profit"] /
    profit_analysis["total_sales"] * 100
)

profit_analysis = profit_analysis.round(2)

print(profit_analysis)

# Visualization 6: Profitability by Delivery Status

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Average profit chart
sns.barplot(
    data=profit_analysis,
    x=profit_analysis.index,
    y="avg_profit",
    color="#3B82F6",
    ax=axes[0]
)

axes[0].set_title("Average Profit by Delivery Status")
axes[0].set_xlabel("")
axes[0].set_ylabel("Average Profit")
axes[0].tick_params(axis="x", rotation=20)
axes[0].bar_label(axes[0].containers[0], fmt="%.2f")

# Profit margin chart
sns.barplot(
    data=profit_analysis,
    x=profit_analysis.index,
    y="profit_margin",
    color="#0D9488",
    ax=axes[1]
)

axes[1].set_title("Profit Margin by Delivery Status")
axes[1].set_xlabel("")
axes[1].set_ylabel("Profit Margin (%)")
axes[1].tick_params(axis="x", rotation=20)
axes[1].bar_label(axes[1].containers[0], fmt="%.2f%%")

plt.tight_layout()
plt.show()
#---------------------------------------------------

# Q9. Which markets generate the highest sales and profit?

market_analysis = valid_deliveries.groupby(
    "market"
).agg(
    total_orders=("order_id", "nunique"),
    total_sales=("order_item_total", "sum"),
    total_profit=("order_profit_per_order", "sum")
)

market_analysis["profit_margin"] = (
    market_analysis["total_profit"] /
    market_analysis["total_sales"] * 100
)

market_analysis = market_analysis.sort_values(
    "total_sales", ascending=False
).round(2)

print(market_analysis)

# Visualization 7: Sales and Profit by Market

market_plot = market_analysis[
    ["total_sales", "total_profit"]
] / 1000000

ax = market_plot.plot(
    kind="bar",
    figsize=(10, 6),
    color=["#3B82F6", "#0D9488"],
    width=0.7
)

plt.title("Sales and Profit by Market", fontsize=15)
plt.xlabel("Market")
plt.ylabel("Amount in Millions")
plt.xticks(rotation=0)
plt.legend(["Total Sales", "Total Profit"])
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.show()

##-------------------------------------------------------------------------------------
# Q10. Which shipping modes perform poorly across markets?

market_shipping = pd.pivot_table(
    valid_deliveries,
    index="market",
    columns="shipping_mode",
    values="late_delivery_risk",
    aggfunc="mean"
) * 100

market_shipping = market_shipping.round(2)

print(market_shipping)
# Q10. Which shipping modes perform poorly across markets?

market_shipping = pd.pivot_table(
    valid_deliveries,
    index="market",
    columns="shipping_mode",
    values="late_delivery_risk",
    aggfunc="mean"
) * 100

market_shipping = market_shipping.round(2)

# Visualization 8: Market and Shipping Mode Heatmap

plt.figure(figsize=(10, 6))

sns.heatmap(
    market_shipping,
    annot=True,
    fmt=".1f",
    cmap="RdYlGn_r",
    linewidths=0.5,
    vmin=0,
    vmax=100,
    cbar_kws={"label": "Late Delivery Rate (%)"}
)

plt.title("Late Delivery Rate by Market and Shipping Mode",
          fontsize=15)

plt.xlabel("Shipping Mode")
plt.ylabel("Market")
plt.tight_layout()
plt.show()

#---------------------------------------------------------------------------
# Final Validation: Order-Level Consistency

print("Total Records:", len(df))

print("Unique Orders:", df["order_id"].nunique())

print("Unique Order Items:", df["order_item_id"].nunique())

# Check consistency within each order
order_check = df.groupby("order_id")[
    ["delivery_status", "late_delivery_risk",
     "shipping_mode", "shipping_delay"]
].nunique()

print("\nInconsistent Orders:")
print((order_check > 1).sum())


# Final KPIs: Order-Level Delivery Performance

orders = df.drop_duplicates(subset="order_id").copy()

eligible_orders = orders[
    orders["delivery_status"] != "Shipping canceled"
]

late_orders = (
    eligible_orders["delivery_status"] == "Late delivery"
).sum()

on_time_orders = eligible_orders["delivery_status"].isin(
    ["Advance shipping", "Shipping on time"]
).sum()

cancelled_orders = (
    orders["delivery_status"] == "Shipping canceled"
).sum()

late_rate = late_orders / len(eligible_orders) * 100

on_time_rate = on_time_orders / len(eligible_orders) * 100

print("Total Orders:", len(orders))
print("Late Orders:", late_orders)
print("On-Time or Early Orders:", on_time_orders)
print("Cancelled Shipments:", cancelled_orders)
print("Late Delivery Rate:", round(late_rate, 2), "%")
print("On-Time or Early Rate:", round(on_time_rate, 2), "%")


# Export Analysis Reports

import os

os.makedirs("analysis_reports", exist_ok=True)

shipping_analysis.to_csv("analysis_reports/shipping_mode_analysis.csv")

region_analysis.to_csv("analysis_reports/regional_analysis.csv")

monthly_analysis.to_csv(
    "analysis_reports/monthly_analysis.csv", index=False
)

category_analysis.to_csv("analysis_reports/category_analysis.csv")

profit_analysis.to_csv("analysis_reports/profit_analysis.csv")

market_analysis.to_csv("analysis_reports/market_analysis.csv")

market_shipping.to_csv("analysis_reports/market_shipping_analysis.csv")

print("All analysis reports exported successfully!")

# Save all visualizations

os.makedirs("visualizations", exist_ok=True)

for i, fig_num in enumerate(plt.get_fignums(), start=1):
    fig = plt.figure(fig_num)

    fig.savefig(
        f"visualizations/chart_{i}.png",
        dpi=300,
        bbox_inches="tight"
    )

print("All visualizations saved successfully!")

























