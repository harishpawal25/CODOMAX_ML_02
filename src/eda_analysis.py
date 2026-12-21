"""
Exploratory Data Analysis (EDA) Module for Sales Data Analysis
==============================================================
Computes business KPIs, monthly revenue trends, top-selling products,
city-wise performance, category revenue breakdown, and quantity metrics.
"""

from pathlib import Path
from typing import Dict, Any
import pandas as pd


def compute_kpis(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Calculate high-level Key Performance Indicators (KPIs) from cleaned sales data.
    """
    total_revenue = float(df["Total Sales"].sum())
    total_orders = int(df["Order ID"].nunique())
    total_quantity = int(df["Quantity"].sum())
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0.0
    unique_products = int(df["Product Name"].nunique())
    unique_cities = int(df.loc[df["City"] != "Unknown", "City"].nunique())

    city_rev = df.groupby("City")["Total Sales"].sum()
    top_city = str(city_rev.idxmax())
    top_city_rev = float(city_rev.max())

    cat_rev = df.groupby("Category")["Total Sales"].sum()
    top_category = str(cat_rev.idxmax())
    top_category_rev = float(cat_rev.max())

    prod_rev = df.groupby("Product Name")["Total Sales"].sum()
    top_product = str(prod_rev.idxmax())
    top_product_rev = float(prod_rev.max())

    return {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "total_quantity": total_quantity,
        "avg_order_value": round(avg_order_value, 2),
        "unique_products": unique_products,
        "unique_cities": unique_cities,
        "top_city": top_city,
        "top_city_revenue": round(top_city_rev, 2),
        "top_category": top_category,
        "top_category_revenue": round(top_category_rev, 2),
        "top_product": top_product,
        "top_product_revenue": round(top_product_rev, 2),
    }


def analyze_monthly_sales(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate revenue, orders, and units sold by month, including MoM growth (%).
    """
    monthly = (
        df.groupby(["Order Month", "Month Name"], as_index=False)
        .agg(
            Total_Revenue=("Total Sales", "sum"),
            Total_Orders=("Order ID", "count"),
            Units_Sold=("Quantity", "sum"),
        )
        .sort_values("Order Month")
        .reset_index(drop=True)
    )
    monthly["Total_Revenue"] = monthly["Total_Revenue"].round(2)
    monthly["MoM_Growth_Pct"] = (monthly["Total_Revenue"].pct_change() * 100).round(2)
    return monthly


def analyze_top_products(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """
    Identify the top N best-selling products ranked by Total Revenue.
    """
    products = (
        df.groupby(["Product Name", "Category"], as_index=False)
        .agg(
            Total_Revenue=("Total Sales", "sum"),
            Units_Sold=("Quantity", "sum"),
            Order_Count=("Order ID", "count"),
            Avg_Unit_Price=("Unit Price", "mean"),
        )
        .sort_values("Total_Revenue", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )
    products["Total_Revenue"] = products["Total_Revenue"].round(2)
    products["Avg_Unit_Price"] = products["Avg_Unit_Price"].round(2)
    return products


def analyze_city_performance(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze revenue, order volume, units sold, and revenue share (%) across cities.
    """
    cities = (
        df.groupby("City", as_index=False)
        .agg(
            Total_Revenue=("Total Sales", "sum"),
            Total_Orders=("Order ID", "count"),
            Units_Sold=("Quantity", "sum"),
            Avg_Order_Value=("Total Sales", "mean"),
        )
        .sort_values("Total_Revenue", ascending=False)
        .reset_index(drop=True)
    )
    total_rev = cities["Total_Revenue"].sum()
    cities["Total_Revenue"] = cities["Total_Revenue"].round(2)
    cities["Avg_Order_Value"] = cities["Avg_Order_Value"].round(2)
    cities["Revenue_Share_Pct"] = ((cities["Total_Revenue"] / total_rev) * 100).round(2)
    return cities


def analyze_category_performance(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze revenue, units sold, and revenue share (%) by product category.
    """
    categories = (
        df.groupby("Category", as_index=False)
        .agg(
            Total_Revenue=("Total Sales", "sum"),
            Total_Orders=("Order ID", "count"),
            Units_Sold=("Quantity", "sum"),
            Avg_Unit_Price=("Unit Price", "mean"),
        )
        .sort_values("Total_Revenue", ascending=False)
        .reset_index(drop=True)
    )
    total_rev = categories["Total_Revenue"].sum()
    categories["Total_Revenue"] = categories["Total_Revenue"].round(2)
    categories["Avg_Unit_Price"] = categories["Avg_Unit_Price"].round(2)
    categories["Revenue_Share_Pct"] = ((categories["Total_Revenue"] / total_rev) * 100).round(2)
    return categories


def run_eda(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Run all exploratory data analysis computations and return structured results.
    """
    kpis = compute_kpis(df)
    monthly = analyze_monthly_sales(df)
    top_products = analyze_top_products(df, top_n=10)
    city_perf = analyze_city_performance(df)
    category_perf = analyze_category_performance(df)

    return {
        "kpis": kpis,
        "monthly_sales": monthly,
        "top_products": top_products,
        "city_performance": city_perf,
        "category_performance": category_perf,
    }


def format_analysis_summary(results: Dict[str, Any]) -> str:
    """
    Format key findings and business insights into a clear executive summary.
    """
    kpis = results["kpis"]
    monthly = results["monthly_sales"]
    top_products = results["top_products"]
    city_perf = results["city_performance"]
    category_perf = results["category_performance"]

    best_month_row = monthly.loc[monthly["Total_Revenue"].idxmax()]
    slowest_month_row = monthly.loc[monthly["Total_Revenue"].idxmin()]

    lines = [
        "=" * 68,
        "SALES DATA ANALYSIS - EXECUTIVE SUMMARY & INSIGHTS",
        "(Note: Computed from simulated sample retail dataset)",
        "=" * 68,
        "",
        "1. OVERALL KEY PERFORMANCE INDICATORS (KPIs)",
        f"   - Total Revenue       : INR {kpis['total_revenue']:,.2f}",
        f"   - Total Orders        : {kpis['total_orders']:,}",
        f"   - Total Units Sold    : {kpis['total_quantity']:,}",
        f"   - Average Order Value : INR {kpis['avg_order_value']:,.2f}",
        f"   - Active Products     : {kpis['unique_products']}",
        f"   - Cities Covered      : {kpis['unique_cities']}",
        "",
        "2. MONTHLY SALES TRENDS",
        f"   - Peak Month          : {best_month_row['Month Name']} "
        f"(INR {best_month_row['Total_Revenue']:,.2f}, {int(best_month_row['Total_Orders'])} orders)",
        f"   - Lowest Month        : {slowest_month_row['Month Name']} "
        f"(INR {slowest_month_row['Total_Revenue']:,.2f}, {int(slowest_month_row['Total_Orders'])} orders)",
        "",
        "3. TOP 5 PRODUCTS BY REVENUE (Out of Top 10 Exported)",
    ]

    for idx, row in top_products.head(5).iterrows():
        lines.append(
            f"   {idx + 1}. {row['Product Name']} ({row['Category']}) - "
            f"INR {row['Total_Revenue']:,.2f} | {int(row['Units_Sold']):,} units"
        )

    lines.extend(["", "4. CITY-WISE PERFORMANCE"])
    for _, row in city_perf.iterrows():
        lines.append(
            f"   - {row['City']:<12}: INR {row['Total_Revenue']:>11,.2f} "
            f"({row['Revenue_Share_Pct']:>5.2f}%) | {int(row['Total_Orders']):>3} orders | "
            f"{int(row['Units_Sold']):>4} units"
        )

    lines.extend(["", "5. CATEGORY-WISE REVENUE BREAKDOWN"])
    for _, row in category_perf.iterrows():
        lines.append(
            f"   - {row['Category']:<22}: INR {row['Total_Revenue']:>11,.2f} "
            f"({row['Revenue_Share_Pct']:>5.2f}%) | {int(row['Units_Sold']):>4} units"
        )

    lines.append("=" * 68)
    return "\n".join(lines)


def save_eda_outputs(results: Dict[str, Any], output_dir: Path) -> None:
    """
    Export EDA summary tables (CSV) and text report to the `outputs/` folder.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    results["monthly_sales"].to_csv(output_dir / "monthly_sales.csv", index=False)
    results["top_products"].to_csv(output_dir / "top_10_products.csv", index=False)
    results["city_performance"].to_csv(output_dir / "city_performance.csv", index=False)
    results["category_performance"].to_csv(output_dir / "category_performance.csv", index=False)

    summary_text = format_analysis_summary(results)
    (output_dir / "analysis_summary.txt").write_text(summary_text, encoding="utf-8")
