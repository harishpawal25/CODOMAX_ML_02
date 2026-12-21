"""
Main Pipeline Runner - Sales Data Analysis Using Python
=======================================================
Codomax Digital Solutions Internship (Week 2)

Orchestrates the full end-to-end workflow:
1. Generate realistic synthetic raw dataset (if not already present).
2. Load and clean raw data, exporting `cleaned_sales_data.csv` and `cleaning_report.txt`.
3. Perform Exploratory Data Analysis (KPIs, monthly trends, top products, cities, categories).
4. Generate all PNG visualizations and the Sales Performance Dashboard.
5. Save tabular results, executive summary, and a console output screenshot.
"""

from pathlib import Path

from generate_dataset import generate_sales_dataset
from data_cleaning import (
    load_raw_data,
    clean_sales_data,
    format_cleaning_report,
    save_cleaned_data,
)
from eda_analysis import run_eda, format_analysis_summary, save_eda_outputs
from visualizations import generate_all_charts, generate_console_screenshot


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    raw_csv_path = project_root / "dataset" / "raw_sales_data.csv"
    cleaned_csv_path = project_root / "dataset" / "cleaned_sales_data.csv"
    output_dir = project_root / "outputs"
    screenshots_dir = output_dir / "screenshots"

    # Step 1: Ensure raw synthetic dataset exists
    if not raw_csv_path.exists():
        print("[1/5] Generating realistic synthetic raw sales dataset...")
        generate_sales_dataset(raw_csv_path)
    else:
        print(f"[1/5] Found existing raw dataset at: {raw_csv_path}")

    # Step 2: Load & clean dataset
    print("[2/5] Loading and cleaning raw sales data...")
    raw_df = load_raw_data(raw_csv_path)
    cleaned_df, cleaning_report = clean_sales_data(raw_df)
    save_cleaned_data(
        cleaned_df,
        cleaning_report,
        cleaned_csv_path,
        output_dir / "cleaning_report.txt",
    )
    cleaning_text = format_cleaning_report(cleaning_report)
    print(cleaning_text)

    # Step 3: Exploratory Data Analysis
    print("\n[3/5] Running Exploratory Data Analysis (EDA)...")
    eda_results = run_eda(cleaned_df)
    save_eda_outputs(eda_results, output_dir)
    summary_text = format_analysis_summary(eda_results)
    print(summary_text)

    # Step 4: Visualizations & Dashboard
    print("\n[4/5] Generating charts and executive Sales Performance Dashboard...")
    generate_all_charts(eda_results, output_dir)

    # Step 5: Save terminal output screenshot preview
    print("[5/5] Saving terminal output screenshot preview...")
    combined_preview = f"{cleaning_text}\n\n{summary_text}"
    generate_console_screenshot(
        combined_preview,
        screenshots_dir / "terminal_output_preview.png",
    )

    print("\nPipeline completed successfully! All deliverables saved to:")
    print(f"  - Cleaned Dataset : {cleaned_csv_path}")
    print(f"  - Outputs & Charts: {output_dir}")


if __name__ == "__main__":
    main()
