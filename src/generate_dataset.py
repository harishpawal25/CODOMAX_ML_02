"""
Dataset Generator for Sales Data Analysis Using Python
======================================================
Generates a realistic synthetic retail sales dataset (CSV) for learning and
portfolio demonstration purposes.

IMPORTANT DISCLAIMER:
This script generates simulated sample data for educational and internship
project use only. It does NOT represent actual sales records of any real company.
"""

from pathlib import Path
import numpy as np
import pandas as pd


def generate_sales_dataset(
    output_path: Path,
    num_orders: int = 1200,
    seed: int = 42,
) -> pd.DataFrame:
    """
    Create a realistic retail sales dataset with intentional data-quality issues
    (missing values, duplicate rows, formatting quirks) so the cleaning pipeline
    can demonstrate real-world preprocessing.

    Parameters
    ----------
    output_path : Path
        Destination path for the raw CSV file.
    num_orders : int
        Base number of unique order rows to generate before adding duplicates.
    seed : int
        Random seed for reproducibility.

    Returns
    -------
    pd.DataFrame
        The generated raw DataFrame saved to `output_path`.
    """
    rng = np.random.default_rng(seed)

    # Realistic electronics & office accessories catalog with base unit prices (INR)
    catalog = [
        # Electronics
        ("Wireless Noise-Cancelling Headphones", "Electronics", 4499.0),
        ("Mechanical Gaming Keyboard", "Electronics", 3299.0),
        ("Ergonomic Wireless Mouse", "Electronics", 1299.0),
        ("27-Inch IPS Full HD Monitor", "Electronics", 14999.0),
        ("USB-C Multiport Hub", "Electronics", 1899.0),
        ("Portable SSD 1TB", "Electronics", 7499.0),
        ("1080p HD Webcam", "Electronics", 2499.0),
        ("Bluetooth Portable Speaker", "Electronics", 2799.0),
        # Mobile & Accessories
        ("Fast Charging Power Bank 20000mAh", "Mobile & Accessories", 1999.0),
        ("65W GaN USB-C Charger", "Mobile & Accessories", 2199.0),
        ("Smart Fitness Watch", "Mobile & Accessories", 3999.0),
        ("True Wireless Earbuds", "Mobile & Accessories", 2499.0),
        ("Magnetic Phone Stand", "Mobile & Accessories", 799.0),
        # Office & Workspace
        ("Adjustable Aluminum Laptop Stand", "Office & Workspace", 1499.0),
        ("Ergonomic Mesh Office Chair", "Office & Workspace", 9499.0),
        ("LED Desk Lamp with Dimmer", "Office & Workspace", 1399.0),
        ("Extended Desk Mat XL", "Office & Workspace", 699.0),
        # Home Appliances
        ("Smart Wi-Fi LED Bulb Pack", "Home Appliances", 1199.0),
        ("HEPA Air Purifier Compact", "Home Appliances", 6999.0),
        ("Electric Kettle 1.5L Steel", "Home Appliances", 1599.0),
    ]

    # Product popularity weights so some items naturally emerge as top sellers
    product_weights = np.array([
        0.09, 0.06, 0.08, 0.04, 0.05, 0.05, 0.04, 0.05,
        0.07, 0.06, 0.06, 0.08, 0.03,
        0.06, 0.03, 0.04, 0.04,
        0.03, 0.02, 0.02,
    ])
    product_weights = product_weights / product_weights.sum()

    # Major Indian commercial cities with realistic demand distribution
    cities = [
        "Bengaluru",
        "Mumbai",
        "New Delhi",
        "Hyderabad",
        "Pune",
        "Chennai",
        "Kolkata",
        "Ahmedabad",
    ]
    city_weights = np.array([0.22, 0.20, 0.17, 0.13, 0.10, 0.08, 0.06, 0.04])
    city_weights = city_weights / city_weights.sum()

    # Seasonal monthly demand weights (Jan-Dec 2025): festive Q4 peak (Oct-Nov)
    month_weights = np.array([
        0.065, 0.060, 0.070, 0.072, 0.078, 0.075,
        0.080, 0.085, 0.090, 0.118, 0.112, 0.095,
    ])
    month_weights = month_weights / month_weights.sum()

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    records = []
    for idx in range(1, num_orders + 1):
        order_id = f"ORD-{20250000 + idx}"

        month = int(rng.choice(np.arange(1, 13), p=month_weights))
        day = int(rng.integers(1, days_in_month[month - 1] + 1))
        order_date = f"2025-{month:02d}-{day:02d}"

        prod_idx = int(rng.choice(len(catalog), p=product_weights))
        product_name, category, base_price = catalog[prod_idx]

        # Slight realistic price variation (+/- 5% promotional fluctuations)
        discount_factor = rng.choice([0.95, 1.0, 1.0, 1.0, 1.05])
        unit_price = round(base_price * discount_factor, 2)

        # Higher-priced items tend to have smaller quantities per order
        if base_price >= 7000:
            quantity = int(rng.choice([1, 1, 1, 2], p=[0.70, 0.15, 0.10, 0.05]))
        elif base_price >= 2500:
            quantity = int(rng.choice([1, 2, 3, 4], p=[0.55, 0.25, 0.12, 0.08]))
        else:
            quantity = int(rng.choice([1, 2, 3, 4, 5], p=[0.35, 0.30, 0.18, 0.10, 0.07]))

        total_sales = round(quantity * unit_price, 2)
        city = str(rng.choice(cities, p=city_weights))

        records.append(
            {
                "Order ID": order_id,
                "Order Date": order_date,
                "Product Name": product_name,
                "Category": category,
                "Quantity": quantity,
                "Unit Price": unit_price,
                "Total Sales": total_sales,
                "City": city,
            }
        )

    df = pd.DataFrame(records)

    # ------------------------------------------------------------------
    # Introduce realistic data quality issues for the cleaning stage
    # ------------------------------------------------------------------
    # 1. Missing values across non-critical & recoverable columns
    missing_qty_idx = rng.choice(df.index, size=14, replace=False)
    df.loc[missing_qty_idx, "Quantity"] = np.nan

    missing_price_idx = rng.choice(df.index.difference(missing_qty_idx), size=10, replace=False)
    df.loc[missing_price_idx, "Unit Price"] = np.nan

    missing_total_idx = rng.choice(df.index, size=18, replace=False)
    df.loc[missing_total_idx, "Total Sales"] = np.nan

    missing_city_idx = rng.choice(df.index, size=12, replace=False)
    df.loc[missing_city_idx, "City"] = np.nan

    missing_date_idx = rng.choice(df.index, size=5, replace=False)
    df.loc[missing_date_idx, "Order Date"] = np.nan

    # 2. Inconsistent date formats & extra whitespace in a few rows
    alt_date_idx = rng.choice(df.dropna(subset=["Order Date"]).index, size=25, replace=False)
    for i in alt_date_idx:
        parts = str(df.loc[i, "Order Date"]).split("-")
        df.loc[i, "Order Date"] = f"{parts[2]}/{parts[1]}/{parts[0]}"

    ws_city_idx = rng.choice(df.dropna(subset=["City"]).index, size=20, replace=False)
    df.loc[ws_city_idx, "City"] = "  " + df.loc[ws_city_idx, "City"].astype(str).str.lower() + " "

    # 3. Deliberate incorrect Total Sales on a few rows to verify recalculation
    bad_total_idx = rng.choice(
        df.dropna(subset=["Quantity", "Unit Price", "Total Sales"]).index,
        size=8,
        replace=False,
    )
    df.loc[bad_total_idx, "Total Sales"] = 0.0

    # 4. Duplicate records (exact copies appended and shuffled)
    dup_rows = df.sample(n=22, random_state=seed)
    df = pd.concat([df, dup_rows], ignore_index=True)

    # Shuffle rows so duplicates and messy rows appear throughout the dataset
    df = df.sample(frac=1.0, random_state=seed).reset_index(drop=True)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    raw_csv = project_root / "dataset" / "raw_sales_data.csv"
    generated_df = generate_sales_dataset(raw_csv)
    print(f"Generated synthetic sales dataset: {raw_csv}")
    print(f"Shape: {generated_df.shape[0]} rows x {generated_df.shape[1]} columns")
