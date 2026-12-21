# Sales Data Analysis Using Python

**Codomax Digital Solutions Internship — Week 2 Project**

An end-to-end, beginner-friendly **Sales Data Analysis** project built with **Python, Pandas, NumPy, Matplotlib, and Seaborn**. It demonstrates real-world data cleaning, exploratory data analysis (EDA), business KPI computation, and executive dashboard visualization on a realistic retail sales dataset.

> **Data Disclaimer:** This project uses a **simulated sample dataset** (`dataset/raw_sales_data.csv`) generated strictly for educational and internship portfolio demonstration purposes. It does not represent actual sales records of any real company.

---

## Project Objective

Analyze a retail sales dataset to uncover actionable business insights across:
- Overall revenue, order volume, units sold, and Average Order Value (AOV)
- Monthly sales trends and seasonality
- Top 10 best-selling products by revenue and unit volume
- City-wise sales performance and market share
- Category-wise revenue contribution

---

## Tech Stack

- **Language:** Python 3.10+
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn
- **Environment:** VS Code / Jupyter Notebook / Google Colab
- **Data Format:** CSV (`dataset/raw_sales_data.csv` & `dataset/cleaned_sales_data.csv`)

---

## Project Structure

```text
Sales-Data-Analysis-Using-Python/
├── dataset/
│   ├── raw_sales_data.csv               # Simulated raw sales data (with intentional quality issues)
│   └── cleaned_sales_data.csv           # Preprocessed, validated dataset ready for analysis
├── notebooks/
│   └── sales_data_analysis.ipynb        # Step-by-step interactive notebook (VS Code & Colab ready)
├── outputs/
│   ├── 01_monthly_sales_trend.png       # Monthly revenue line chart
│   ├── 02_top_10_products.png           # Top 10 products horizontal bar chart
│   ├── 03_city_wise_sales.png           # City-wise revenue & share bar chart
│   ├── 04_category_revenue_pie.png      # Category revenue share pie chart
│   ├── 05_sales_performance_dashboard.png # Executive KPI + 4-panel dashboard
│   ├── analysis_summary.txt             # Text report of KPIs and insights
│   ├── cleaning_report.txt              # Before/after data cleaning audit
│   ├── monthly_sales.csv                # Monthly trend metrics table
│   ├── top_10_products.csv              # Top 10 products summary table
│   ├── city_performance.csv             # City performance summary table
│   ├── category_performance.csv         # Category performance summary table
│   └── screenshots/
│       └── terminal_output_preview.png  # Screenshot of full pipeline console output
├── src/
│   ├── generate_dataset.py              # Reproducible synthetic dataset generator
│   ├── data_cleaning.py                 # Data cleaning & validation pipeline
│   ├── eda_analysis.py                  # KPI & EDA computations
│   ├── visualizations.py                # Matplotlib & Seaborn chart builders
│   └── main.py                          # End-to-end pipeline runner
├── requirements.txt                     # Python dependencies
└── README.md                            # Project documentation
```

---

## Dataset Schema

| Column | Description |
| :--- | :--- |
| `Order ID` | Unique identifier for each order (e.g., `ORD-20250001`) |
| `Order Date` | Date of purchase (`YYYY-MM-DD` after cleaning) |
| `Product Name` | Name of the purchased item (20 realistic tech & office products) |
| `Category` | Product category (`Electronics`, `Mobile & Accessories`, `Office & Workspace`, `Home Appliances`) |
| `Quantity` | Number of units purchased in the order |
| `Unit Price` | Price per unit in INR |
| `Total Sales` | Order revenue (`Quantity * Unit Price`) in INR |
| `City` | Customer city (Bengaluru, Mumbai, New Delhi, Hyderabad, Pune, Chennai, Kolkata, Ahmedabad) |

---

## Step-by-Step Workflow

### 1. Data Cleaning (`src/data_cleaning.py`)
The raw dataset (`1,222` rows) includes realistic quality issues: duplicate records, mixed date formats (`YYYY-MM-DD` and `DD/MM/YYYY`), extra whitespace, inconsistent casing, missing values, and mismatched `Total Sales`.
- Standardized text formatting and normalized `City` casing.
- Removed `22` duplicate records.
- Parsed `Order Date` to `datetime64` and converted numeric columns safely.
- Dropped `5` rows missing critical `Order Date` keys; recovered/imputed `10` `Unit Price` values, `14` `Quantity` values, and `12` missing `City` entries (`"Unknown"`).
- Recalculated `Total Sales = Quantity * Unit Price` across `29` missing/mismatched rows.
- Exported **1,195 clean rows** with **0 missing values** to `dataset/cleaned_sales_data.csv`.

### 2. Exploratory Data Analysis (`src/eda_analysis.py`)
Key findings from the cleaned simulated dataset:
- **Total Revenue:** `INR 6,553,899.60`
- **Total Orders:** `1,195`
- **Total Units Sold:** `2,333`
- **Average Order Value (AOV):** `INR 5,484.43`
- **Peak Month:** **December 2025** (`INR 758,398.90` across `128` orders)
- **Top Product (Revenue):** **27-Inch IPS Full HD Monitor** (`INR 756,699.55` | `50` units)
- **Top Product (Volume):** **True Wireless Earbuds** (`217` units | `INR 542,532.90`)
- **Top City:** **Bengaluru** (`INR 1,414,792.35` — `21.59%` of revenue)
- **Top Category:** **Electronics** (`INR 3,435,742.50` — `52.42%` of revenue)

---

## Visual Outputs & Dashboard

### Executive Sales Performance Dashboard
![Sales Performance Dashboard](outputs/05_sales_performance_dashboard.png)

### Individual Analytical Charts

| Monthly Sales Revenue Trend | Top 10 Best-Selling Products |
| :---: | :---: |
| ![Monthly Sales Trend](outputs/01_monthly_sales_trend.png) | ![Top 10 Products](outputs/02_top_10_products.png) |

| City-wise Sales Performance | Category-wise Revenue Share |
| :---: | :---: |
| ![City-wise Sales](outputs/03_city_wise_sales.png) | ![Category Revenue Pie](outputs/04_category_revenue_pie.png) |

### Console Output Screenshot
![Terminal Output Preview](outputs/screenshots/terminal_output_preview.png)

---

## How to Run Locally (VS Code / Terminal)

1. **Clone or download the project folder** and navigate into it:
   ```bash
   cd Sales-Data-Analysis-Using-Python
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the complete Python pipeline:**
   ```bash
   python src/main.py
   ```
4. **Or open the interactive notebook:**
   Open `notebooks/sales_data_analysis.ipynb` in VS Code / Jupyter Notebook (or upload to Google Colab) and run all cells sequentially.

---

## Author & Internship Info

- **Internship:** Codomax Digital Solutions — Data Analytics / Python Internship (Week 2)
- **Project:** Sales Data Analysis Using Python
