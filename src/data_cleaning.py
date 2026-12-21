"""
Data Cleaning Module for Sales Data Analysis Using Python
=========================================================
Loads the raw CSV dataset, performs systematic data cleaning, logs every step
clearly for beginners, and exports the cleaned dataset plus a cleaning report.
"""

from pathlib import Path
from typing import Dict, Any, Tuple
import numpy as np
import pandas as pd


def load_raw_data(csv_path: Path) -> pd.DataFrame:
    """
    Read the raw sales CSV file into a pandas DataFrame.

    Parameters
    ----------
    csv_path : Path
        Path to the raw CSV dataset.

    Returns
    -------
    pd.DataFrame
        Raw DataFrame as loaded from disk.
    """
    return pd.read_csv(csv_path)


def clean_sales_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Clean and standardize the raw sales dataset.

    Cleaning steps performed:
    1. Standardize text formatting (strip whitespace, normalize City/Category casing).
    2. Remove exact duplicate records and duplicate Order IDs.
    3. Parse and validate `Order Date` (handles mixed formats like YYYY-MM-DD and DD/MM/YYYY).
    4. Convert numeric columns (`Quantity`, `Unit Price`, `Total Sales`) to proper numeric types.
    5. Handle missing values:
       - Drop rows missing essential keys (`Order ID`, `Order Date`, `Product Name`).
       - Recover `Unit Price` from median price of the same `Product Name` when missing.
       - Recover `Quantity` using `Total Sales / Unit Price` when possible, otherwise product median.
       - Fill missing `City` values with `"Unknown"`.
    6. Recalculate `Total Sales = Quantity * Unit Price` to ensure 100% arithmetic accuracy.
    7. Add helper time columns (`Order Month`, `Month Name`) for trend analysis.

    Parameters
    ----------
    df : pd.DataFrame
        Raw sales DataFrame.

    Returns
    -------
    Tuple[pd.DataFrame, Dict[str, Any]]
        Cleaned DataFrame sorted by Order Date, and a dictionary containing
        cleaning metrics for reporting.
    """
    cleaned = df.copy()
    report: Dict[str, Any] = {
        "raw_rows": int(len(cleaned)),
        "raw_columns": int(cleaned.shape[1]),
        "missing_before": cleaned.isna().sum().to_dict(),
        "exact_duplicates_before": int(cleaned.duplicated().sum()),
    }

    # Step 1: Standardize text columns (strip extra spaces and fix inconsistent casing)
    text_columns = ["Order ID", "Product Name", "Category", "City"]
    for col in text_columns:
        # Preserve NaN while stripping whitespace from non-null strings
        cleaned[col] = cleaned[col].where(
            cleaned[col].isna(),
            cleaned[col].astype(str).str.strip(),
        )

    # Normalize City casing (e.g., "  mumbai " -> "Mumbai")
    cleaned["City"] = cleaned["City"].where(
        cleaned["City"].isna(),
        cleaned["City"].astype(str).str.title(),
    )

    # Step 2: Remove duplicate records (first exact duplicates, then duplicate Order IDs)
    rows_before_dedup = len(cleaned)
    cleaned = cleaned.drop_duplicates()
    cleaned = cleaned.drop_duplicates(subset=["Order ID"], keep="first")
    report["duplicates_removed"] = int(rows_before_dedup - len(cleaned))

    # Step 3: Correct data types - parse mixed Order Date formats safely
    cleaned["Order Date"] = pd.to_datetime(
        cleaned["Order Date"],
        format="mixed",
        dayfirst=True,
        errors="coerce",
    )

    # Convert numeric columns cleanly
    for num_col in ["Quantity", "Unit Price", "Total Sales"]:
        cleaned[num_col] = pd.to_numeric(cleaned[num_col], errors="coerce")

    # Step 4: Drop rows missing critical identifiers (cannot analyze without Date or Product)
    rows_before_drop = len(cleaned)
    cleaned = cleaned.dropna(subset=["Order ID", "Order Date", "Product Name"]).copy()
    report["rows_dropped_missing_keys"] = int(rows_before_drop - len(cleaned))

    # Step 5: Handle missing values in City, Unit Price, and Quantity
    missing_cities_filled = int(cleaned["City"].isna().sum())
    cleaned["City"] = cleaned["City"].fillna("Unknown")
    report["missing_cities_filled"] = missing_cities_filled

    # Impute missing Unit Price using the median price of that specific Product Name
    product_median_price = cleaned.groupby("Product Name")["Unit Price"].transform("median")
    overall_median_price = cleaned["Unit Price"].median()
    prices_imputed = int(cleaned["Unit Price"].isna().sum())
    cleaned["Unit Price"] = cleaned["Unit Price"].fillna(product_median_price).fillna(overall_median_price)
    report["unit_prices_imputed"] = prices_imputed

    # Recover missing Quantity from Total Sales / Unit Price when available, else product median
    qty_missing_mask = cleaned["Quantity"].isna()
    qty_recovered_count = int(qty_missing_mask.sum())
    can_infer_qty = qty_missing_mask & cleaned["Total Sales"].notna() & (cleaned["Unit Price"] > 0)
    cleaned.loc[can_infer_qty, "Quantity"] = np.round(
        cleaned.loc[can_infer_qty, "Total Sales"] / cleaned.loc[can_infer_qty, "Unit Price"]
    )

    product_median_qty = cleaned.groupby("Product Name")["Quantity"].transform("median")
    cleaned["Quantity"] = cleaned["Quantity"].fillna(product_median_qty).fillna(1)
    report["quantities_imputed"] = qty_recovered_count

    # Enforce positive integer Quantity and float Unit Price
    cleaned["Quantity"] = cleaned["Quantity"].clip(lower=1).round().astype(int)
    cleaned["Unit Price"] = cleaned["Unit Price"].round(2).astype(float)

    # Step 6: Recalculate Total Sales to fix missing or mismatched values
    expected_total = (cleaned["Quantity"] * cleaned["Unit Price"]).round(2)
    mismatched_totals = int(
        (cleaned["Total Sales"].isna() | (np.abs(cleaned["Total Sales"] - expected_total) > 0.01)).sum()
    )
    cleaned["Total Sales"] = expected_total
    report["total_sales_recalculated"] = mismatched_totals

    # Step 7: Add useful derived time columns and sort chronologically
    cleaned = cleaned.sort_values("Order Date").reset_index(drop=True)
    cleaned["Order Month"] = cleaned["Order Date"].dt.to_period("M").astype(str)
    cleaned["Month Name"] = cleaned["Order Date"].dt.strftime("%b %Y")

    report["cleaned_rows"] = int(len(cleaned))
    report["cleaned_columns"] = int(cleaned.shape[1])
    report["missing_after"] = cleaned.isna().sum().to_dict()
    report["total_revenue"] = float(round(cleaned["Total Sales"].sum(), 2))

    return cleaned, report


def format_cleaning_report(report: Dict[str, Any]) -> str:
    """Create a readable text summary of all data-cleaning actions taken."""
    lines = [
        "=" * 60,
        "DATA CLEANING REPORT - SALES DATA ANALYSIS",
        "=" * 60,
        f"Raw Dataset Rows             : {report['raw_rows']:,}",
        f"Exact Duplicate Rows Found   : {report['exact_duplicates_before']:,}",
        f"Total Duplicates Removed     : {report['duplicates_removed']:,}",
        f"Rows Dropped (Missing Keys)  : {report['rows_dropped_missing_keys']:,}",
        f"Missing Cities Filled        : {report['missing_cities_filled']:,}",
        f"Unit Prices Imputed          : {report['unit_prices_imputed']:,}",
        f"Quantities Imputed/Recovered : {report['quantities_imputed']:,}",
        f"Total Sales Recalculated     : {report['total_sales_recalculated']:,}",
        f"Final Cleaned Dataset Rows   : {report['cleaned_rows']:,}",
        f"Cleaned Total Revenue (INR)  : {report['total_revenue']:,.2f}",
        "",
        "Missing Values Before Cleaning:",
    ]
    for col, count in report["missing_before"].items():
        lines.append(f"  - {col:<15}: {count}")

    lines.append("")
    lines.append("Missing Values After Cleaning:")
    for col, count in report["missing_after"].items():
        lines.append(f"  - {col:<15}: {count}")
    lines.append("=" * 60)
    return "\n".join(lines)


def save_cleaned_data(
    cleaned_df: pd.DataFrame,
    report: Dict[str, Any],
    cleaned_csv_path: Path,
    report_path: Path,
) -> None:
    """Save the cleaned DataFrame to CSV and write the cleaning audit report."""
    cleaned_csv_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    # Save cleaned dataset with the core 8 columns cleanly ordered (plus Order Month if useful,
    # keeping standard columns first for clarity)
    export_cols = [
        "Order ID",
        "Order Date",
        "Product Name",
        "Category",
        "Quantity",
        "Unit Price",
        "Total Sales",
        "City",
    ]
    cleaned_df[export_cols].to_csv(cleaned_csv_path, index=False)
    report_path.write_text(format_cleaning_report(report), encoding="utf-8")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    raw_df = load_raw_data(root / "dataset" / "raw_sales_data.csv")
    clean_df, clean_report = clean_sales_data(raw_df)
    save_cleaned_data(
        clean_df,
        clean_report,
        root / "dataset" / "cleaned_sales_data.csv",
        root / "outputs" / "cleaning_report.txt",
    )
    print(format_cleaning_report(clean_report))
