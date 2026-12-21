"""
Visualization Module for Sales Data Analysis Using Python
=========================================================
Generates publication-quality Matplotlib & Seaborn charts and a cohesive
executive Sales Performance Dashboard, saving all outputs as PNG files.
"""

from pathlib import Path
from typing import Dict, Any
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.ticker as ticker
import seaborn as sns
import pandas as pd


# Global visual style configuration
PALETTE_PRIMARY = "#1E3A8A"     # Deep Navy
PALETTE_SECONDARY = "#2563EB"   # Royal Blue
PALETTE_ACCENT = "#0EA5E9"      # Sky Blue
PALETTE_TEAL = "#0D9488"        # Teal
PALETTE_AMBER = "#D97706"       # Warm Amber
PALETTE_BG = "#F8FAFC"          # Subtle Slate Background
TEXT_DARK = "#0F172A"
TEXT_MUTED = "#475569"
GRID_COLOR = "#E2E8F0"


def _configure_style() -> None:
    """Apply consistent Seaborn and Matplotlib styling across all figures."""
    sns.set_theme(style="whitegrid")
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#CBD5E1",
            "axes.linewidth": 0.9,
            "axes.titleweight": "bold",
            "axes.labelcolor": TEXT_DARK,
            "xtick.color": TEXT_MUTED,
            "ytick.color": TEXT_MUTED,
            "grid.color": GRID_COLOR,
            "grid.linestyle": "--",
            "grid.alpha": 0.7,
            "font.family": "DejaVu Sans",
        }
    )


def _format_inr_compact(value: float) -> str:
    """Format large INR numbers into compact readable strings (e.g., 4.25L or 1.82M)."""
    if value >= 1_000_000:
        return f"INR {value / 1_000_000:.2f}M"
    if value >= 1_000:
        return f"INR {value / 1_000:.1f}K"
    return f"INR {value:,.0f}"


def plot_monthly_sales_trend(monthly_df: pd.DataFrame, output_path: Path) -> None:
    """
    Create and save the Monthly Sales Line Chart.
    """
    _configure_style()
    fig, ax = plt.subplots(figsize=(12, 6))

    x = range(len(monthly_df))
    y = monthly_df["Total_Revenue"].values
    labels = monthly_df["Month Name"].tolist()

    ax.plot(
        x,
        y,
        color=PALETTE_SECONDARY,
        linewidth=2.8,
        marker="o",
        markersize=8,
        markerfacecolor="white",
        markeredgewidth=2.4,
        markeredgecolor=PALETTE_PRIMARY,
        label="Monthly Revenue",
        zorder=3,
    )
    ax.fill_between(x, y, color=PALETTE_ACCENT, alpha=0.14, zorder=2)

    # Highlight peak month
    peak_idx = int(monthly_df["Total_Revenue"].idxmax())
    peak_val = float(monthly_df.loc[peak_idx, "Total_Revenue"])
    ax.scatter(
        [peak_idx],
        [peak_val],
        color=PALETTE_AMBER,
        s=130,
        zorder=4,
        label=f"Peak Month ({labels[peak_idx]})",
    )

    # Annotate data points cleanly
    y_offset = max(y) * 0.03
    for i, val in enumerate(y):
        ax.text(
            i,
            val + y_offset,
            f"{val / 1000:.0f}K",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold" if i == peak_idx else "normal",
            color=PALETTE_AMBER if i == peak_idx else TEXT_DARK,
        )

    ax.set_title("Monthly Sales Revenue Trend (2025)", fontsize=15, pad=16, color=TEXT_DARK)
    ax.set_xlabel("Month", fontsize=11, labelpad=10)
    ax.set_ylabel("Total Revenue (INR)", fontsize=11, labelpad=10)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, rotation=30, ha="right")
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"INR {v/1000:,.0f}K"))
    ax.set_ylim(0, max(y) * 1.18)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="white", edgecolor="#E2E8F0", loc="upper left")

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=220, bbox_inches="tight")
    plt.close(fig)


def plot_top_products(top_products_df: pd.DataFrame, output_path: Path) -> None:
    """
    Create and save the Top 10 Best-Selling Products Horizontal Bar Chart.
    """
    _configure_style()
    plot_df = top_products_df.sort_values("Total_Revenue", ascending=True).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(12, 7))
    colors = sns.color_palette("Blues_d", n_colors=len(plot_df))

    bars = ax.barh(
        plot_df["Product Name"],
        plot_df["Total_Revenue"],
        color=colors,
        edgecolor="none",
        height=0.65,
    )

    max_rev = plot_df["Total_Revenue"].max()
    for bar, (_, row) in zip(bars, plot_df.iterrows()):
        width = bar.get_width()
        label_text = f"  {_format_inr_compact(width)} ({int(row['Units_Sold'])} units)"
        ax.text(
            width,
            bar.get_y() + bar.get_height() / 2,
            label_text,
            va="center",
            ha="left",
            fontsize=9,
            color=TEXT_DARK,
            fontweight="semibold",
        )

    ax.set_title("Top 10 Best-Selling Products by Revenue", fontsize=15, pad=16, color=TEXT_DARK)
    ax.set_xlabel("Total Revenue (INR)", fontsize=11, labelpad=10)
    ax.set_ylabel("")
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"INR {v/1000:,.0f}K"))
    ax.set_xlim(0, max_rev * 1.28)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", visible=False)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=220, bbox_inches="tight")
    plt.close(fig)


def plot_city_performance(city_df: pd.DataFrame, output_path: Path) -> None:
    """
    Create and save the City-wise Sales Performance Bar Chart.
    """
    _configure_style()
    fig, ax = plt.subplots(figsize=(12, 6))

    palette = [PALETTE_PRIMARY if i == 0 else PALETTE_SECONDARY if i < 3 else "#60A5FA" for i in range(len(city_df))]
    bars = ax.bar(
        city_df["City"],
        city_df["Total_Revenue"],
        color=palette,
        width=0.6,
        zorder=3,
    )

    max_val = city_df["Total_Revenue"].max()
    for bar, (_, row) in zip(bars, city_df.iterrows()):
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height + max_val * 0.02,
            f"{_format_inr_compact(height)}\n({row['Revenue_Share_Pct']:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="semibold",
            color=TEXT_DARK,
        )

    ax.set_title("City-wise Sales Revenue Performance", fontsize=15, pad=16, color=TEXT_DARK)
    ax.set_xlabel("City", fontsize=11, labelpad=10)
    ax.set_ylabel("Total Revenue (INR)", fontsize=11, labelpad=10)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"INR {v/1000:,.0f}K"))
    ax.set_ylim(0, max_val * 1.18)
    plt.xticks(rotation=20, ha="right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", visible=False)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=220, bbox_inches="tight")
    plt.close(fig)


def plot_category_pie(category_df: pd.DataFrame, output_path: Path) -> None:
    """
    Create and save the Category-wise Revenue Pie Chart.
    """
    _configure_style()
    fig, ax = plt.subplots(figsize=(10, 6.5))

    colors = ["#1E3A8A", "#2563EB", "#0D9488", "#F59E0B", "#64748B"][: len(category_df)]
    explode = [0.04 if i == 0 else 0.015 for i in range(len(category_df))]

    wedges, texts, autotexts = ax.pie(
        category_df["Total_Revenue"],
        labels=None,
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        explode=explode,
        pctdistance=0.75,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )

    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontsize(10.5)
        autotext.set_fontweight("bold")

    legend_labels = [
        f"{row['Category']} — {_format_inr_compact(row['Total_Revenue'])} ({int(row['Units_Sold']):,} units)"
        for _, row in category_df.iterrows()
    ]
    ax.legend(
        wedges,
        legend_labels,
        title="Product Categories",
        title_fontsize=10.5,
        loc="center left",
        bbox_to_anchor=(0.95, 0.5),
        frameon=True,
        facecolor="white",
        edgecolor="#E2E8F0",
        fontsize=9.5,
    )

    ax.set_title("Revenue Share by Product Category", fontsize=15, pad=16, color=TEXT_DARK)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=220, bbox_inches="tight")
    plt.close(fig)


def plot_sales_dashboard(results: Dict[str, Any], output_path: Path) -> None:
    """
    Create a unified executive Sales Performance Dashboard combining
    KPI summary cards and 4 core analytical charts in a single PNG.
    """
    _configure_style()

    kpis = results["kpis"]
    monthly_df = results["monthly_sales"]
    top5_df = results["top_products"].head(5).sort_values("Total_Revenue", ascending=True)
    city_df = results["city_performance"]
    category_df = results["category_performance"]

    fig = plt.figure(figsize=(19, 12.5), facecolor=PALETTE_BG)
    gs = fig.add_gridspec(
        nrows=4,
        ncols=4,
        height_ratios=[0.65, 1.0, 2.5, 2.5],
        hspace=0.48,
        wspace=0.42,
    )

    # --- Header Banner ---
    ax_header = fig.add_subplot(gs[0, :])
    ax_header.set_facecolor(PALETTE_PRIMARY)
    ax_header.set_xticks([])
    ax_header.set_yticks([])
    for spine in ax_header.spines.values():
        spine.set_visible(False)

    ax_header.text(
        0.02,
        0.62,
        "SALES PERFORMANCE DASHBOARD — 2025",
        fontsize=20,
        fontweight="bold",
        color="white",
        va="center",
        transform=ax_header.transAxes,
    )
    ax_header.text(
        0.02,
        0.24,
        "Codomax Digital Solutions Internship (Week 2)  |  Simulated Sample Retail Dataset  |  Python, Pandas, Matplotlib & Seaborn",
        fontsize=10.5,
        color="#CBD5E1",
        va="center",
        transform=ax_header.transAxes,
    )

    # --- Row 1: KPI Cards ---
    kpi_cards = [
        ("TOTAL REVENUE", _format_inr_compact(kpis["total_revenue"]), f"INR {kpis['total_revenue']:,.0f}", PALETTE_PRIMARY),
        ("TOTAL ORDERS", f"{kpis['total_orders']:,}", f"Across {kpis['unique_cities']} Cities", PALETTE_SECONDARY),
        ("TOTAL UNITS SOLD", f"{kpis['total_quantity']:,}", f"{kpis['unique_products']} Active Products", PALETTE_TEAL),
        ("AVG ORDER VALUE", f"INR {kpis['avg_order_value']:,.2f}", f"Top City: {kpis['top_city']}", PALETTE_AMBER),
    ]

    for col_idx, (title, main_val, sub_val, accent_color) in enumerate(kpi_cards):
        ax_kpi = fig.add_subplot(gs[1, col_idx])
        ax_kpi.set_facecolor("white")
        ax_kpi.set_xticks([])
        ax_kpi.set_yticks([])
        for spine in ax_kpi.spines.values():
            spine.set_edgecolor("#CBD5E1")
            spine.set_linewidth(1.0)

        # Left accent bar inside KPI card
        accent_bar = patches.Rectangle(
            (0, 0), 0.035, 1.0, transform=ax_kpi.transAxes, color=accent_color, clip_on=False
        )
        ax_kpi.add_patch(accent_bar)

        ax_kpi.text(0.10, 0.76, title, fontsize=9.5, fontweight="bold", color=TEXT_MUTED, transform=ax_kpi.transAxes)
        ax_kpi.text(0.10, 0.44, main_val, fontsize=17, fontweight="bold", color=TEXT_DARK, transform=ax_kpi.transAxes)
        ax_kpi.text(0.10, 0.16, sub_val, fontsize=9.5, color=accent_color, fontweight="semibold", transform=ax_kpi.transAxes)

    # --- Panel 1 (Top-Left): Monthly Revenue Trend ---
    ax_m = fig.add_subplot(gs[2, 0:2])
    x_m = range(len(monthly_df))
    y_m = monthly_df["Total_Revenue"].values
    ax_m.plot(x_m, y_m, color=PALETTE_SECONDARY, linewidth=2.4, marker="o", markersize=6, markerfacecolor="white", markeredgewidth=2)
    ax_m.fill_between(x_m, y_m, color=PALETTE_ACCENT, alpha=0.14)
    ax_m.set_title("Monthly Revenue Trend", fontsize=12.5, pad=10, color=TEXT_DARK)
    ax_m.set_xticks(list(x_m))
    ax_m.set_xticklabels([m.split()[0] for m in monthly_df["Month Name"]], fontsize=9)
    ax_m.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"{v/1000:.0f}K"))
    ax_m.set_ylabel("Revenue (INR)", fontsize=9.5)
    ax_m.spines["top"].set_visible(False)
    ax_m.spines["right"].set_visible(False)

    # --- Panel 2 (Top-Right): Top 5 Products ---
    ax_p = fig.add_subplot(gs[2, 2:4])
    # Wrap long product names so they never collide with the left subplot
    short_labels = [
        name if len(name) <= 22 else name[:20].rstrip() + "..."
        for name in top5_df["Product Name"]
    ]
    p_bars = ax_p.barh(short_labels, top5_df["Total_Revenue"], color=PALETTE_PRIMARY, height=0.58)
    for bar in p_bars:
        w = bar.get_width()
        ax_p.text(w, bar.get_y() + bar.get_height() / 2, f"  {_format_inr_compact(w)}", va="center", fontsize=8.5, fontweight="semibold")
    ax_p.set_title("Top 5 Best-Selling Products", fontsize=12.5, pad=10, color=TEXT_DARK)
    ax_p.xaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"{v/1000:.0f}K"))
    ax_p.set_xlim(0, top5_df["Total_Revenue"].max() * 1.30)
    ax_p.tick_params(axis="y", labelsize=9)
    ax_p.spines["top"].set_visible(False)
    ax_p.spines["right"].set_visible(False)
    ax_p.grid(axis="y", visible=False)

    # --- Panel 3 (Bottom-Left): City-wise Revenue ---
    ax_c = fig.add_subplot(gs[3, 0:2])
    c_bars = ax_c.bar(city_df["City"], city_df["Total_Revenue"], color=PALETTE_TEAL, width=0.58)
    for bar in c_bars:
        h = bar.get_height()
        ax_c.text(bar.get_x() + bar.get_width() / 2, h, f"{h/1000:.0f}K", ha="center", va="bottom", fontsize=8.5, fontweight="semibold")
    ax_c.set_title("City-wise Revenue Performance", fontsize=12.5, pad=10, color=TEXT_DARK)
    ax_c.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"{v/1000:.0f}K"))
    ax_c.set_ylim(0, city_df["Total_Revenue"].max() * 1.15)
    ax_c.tick_params(axis="x", rotation=20)
    ax_c.spines["top"].set_visible(False)
    ax_c.spines["right"].set_visible(False)
    ax_c.grid(axis="x", visible=False)

    # --- Panel 4 (Bottom-Right): Category Revenue Share (Donut Chart) ---
    ax_cat = fig.add_subplot(gs[3, 2:4])
    cat_colors = ["#1E3A8A", "#2563EB", "#0D9488", "#F59E0B"][: len(category_df)]
    wedges, _, autotexts = ax_cat.pie(
        category_df["Total_Revenue"],
        autopct="%1.1f%%",
        startangle=135,
        colors=cat_colors,
        pctdistance=0.73,
        wedgeprops={"width": 0.54, "edgecolor": "white", "linewidth": 2},
    )
    for at in autotexts:
        at.set_color("white")
        at.set_fontsize(8.5)
        at.set_fontweight("bold")
    ax_cat.legend(
        wedges,
        [f"{r['Category']} ({_format_inr_compact(r['Total_Revenue'])})" for _, r in category_df.iterrows()],
        loc="center left",
        bbox_to_anchor=(0.92, 0.5),
        fontsize=9,
        frameon=True,
        facecolor="white",
    )
    ax_cat.set_title("Category-wise Revenue Share", fontsize=12.5, pad=10, color=TEXT_DARK)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=220, bbox_inches="tight", facecolor=PALETTE_BG)
    plt.close(fig)


def generate_console_screenshot(text_content: str, output_path: Path) -> None:
    """
    Render the terminal analysis output as a clean dark-mode PNG screenshot
    for internship submission and GitHub README preview.
    """
    lines = text_content.splitlines()
    fig_height = max(6.5, len(lines) * 0.24 + 1.0)
    fig, ax = plt.subplots(figsize=(12, fig_height), facecolor="#0F172A")
    ax.set_facecolor("#0F172A")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    # Top macOS/VS Code style terminal dots
    for idx, dot_color in enumerate(["#EF4444", "#F59E0B", "#10B981"]):
        ax.scatter([0.025 + idx * 0.022], [0.975], color=dot_color, s=70, transform=ax.transAxes)
    ax.text(
        0.5,
        0.975,
        "python src/main.py — Sales Data Analysis Output",
        color="#94A3B8",
        fontsize=9.5,
        ha="center",
        va="center",
        transform=ax.transAxes,
        fontfamily="DejaVu Sans Mono",
    )

    ax.text(
        0.025,
        0.935,
        text_content,
        color="#E2E8F0",
        fontsize=9.5,
        va="top",
        ha="left",
        transform=ax.transAxes,
        fontfamily="DejaVu Sans Mono",
        linespacing=1.35,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=180, bbox_inches="tight", facecolor="#0F172A")
    plt.close(fig)


def generate_all_charts(results: Dict[str, Any], output_dir: Path) -> None:
    """
    Generate and save all individual charts and the executive dashboard.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    plot_monthly_sales_trend(results["monthly_sales"], output_dir / "01_monthly_sales_trend.png")
    plot_top_products(results["top_products"], output_dir / "02_top_10_products.png")
    plot_city_performance(results["city_performance"], output_dir / "03_city_wise_sales.png")
    plot_category_pie(results["category_performance"], output_dir / "04_category_revenue_pie.png")
    plot_sales_dashboard(results, output_dir / "05_sales_performance_dashboard.png")
