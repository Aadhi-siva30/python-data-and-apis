"""Analyze sample sales data, create charts/reports, and consume a demo REST API."""
from pathlib import Path
import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "output"


def load_and_clean_data(path=DATA_FILE):
    """Load CSV, normalize columns, remove duplicates, and clean required fields."""
    frame = pd.read_csv(path)
    frame.columns = frame.columns.str.strip().str.lower()
    frame = frame.drop_duplicates(subset="order_id")
    for column in ["product", "category", "region"]:
        frame[column] = frame[column].astype("string").str.strip()
        frame[column] = frame[column].replace("", pd.NA)
    for column in ["units", "unit_price"]:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    frame["date"] = pd.to_datetime(frame["date"], errors="coerce")
    frame = frame.dropna(subset=["order_id", "date", "product", "units", "unit_price"])
    frame["category"] = frame["category"].fillna("Unknown")
    frame["region"] = frame["region"].fillna("Unknown")
    frame = frame[(frame["units"] > 0) & (frame["unit_price"] >= 0)].copy()
    frame["revenue"] = frame["units"] * frame["unit_price"]
    return frame


def analyze_sales(frame):
    """Use NumPy and Pandas to calculate summary metrics and grouped tables."""
    revenue = frame["revenue"].to_numpy(dtype=float)
    summary = {
        "orders": int(frame["order_id"].nunique()),
        "units_sold": int(frame["units"].sum()),
        "total_revenue": float(np.sum(revenue)),
        "average_order_revenue": float(np.mean(revenue)) if len(revenue) else 0.0,
        "median_order_revenue": float(np.median(revenue)) if len(revenue) else 0.0,
    }
    category_summary = (frame.groupby("category", as_index=False)
                        .agg(orders=("order_id", "nunique"), units=("units", "sum"),
                             revenue=("revenue", "sum"))
                        .sort_values("revenue", ascending=False))
    monthly_summary = (frame.assign(month=frame["date"].dt.to_period("M").astype(str))
                       .groupby("month", as_index=False)["revenue"].sum())
    region_summary = (frame.groupby("region", as_index=False)["revenue"].sum()
                      .sort_values("revenue", ascending=False))
    return summary, category_summary, monthly_summary, region_summary


def fetch_demo_api_posts(limit=10):
    """Fetch sample JSON posts; return a small table or an empty frame on network errors."""
    url = f"https://jsonplaceholder.typicode.com/posts?_limit={limit}"
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, list):
            raise ValueError("Expected the API to return a list of posts")
        posts = pd.DataFrame(payload)
        return posts[["userId", "id", "title"]] if not posts.empty else pd.DataFrame()
    except (requests.RequestException, ValueError, json.JSONDecodeError) as error:
        print(f"Demo API unavailable right now: {error}")
        return pd.DataFrame()


def create_charts(frame, category_summary, monthly_summary):
    OUTPUT_DIR.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    sns.barplot(data=category_summary, x="category", y="revenue", hue="category",
                legend=False, ax=axes[0], palette="crest")
    axes[0].set_title("Revenue by category")
    axes[0].set_xlabel("Category")
    axes[0].set_ylabel("Revenue (sample units)")
    sns.lineplot(data=monthly_summary, x="month", y="revenue", marker="o", ax=axes[1])
    axes[1].set_title("Monthly revenue")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Revenue (sample units)")
    axes[1].tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sales_analysis.png", dpi=150)
    plt.close(fig)


def write_report(summary, category_summary, monthly_summary, posts):
    OUTPUT_DIR.mkdir(exist_ok=True)
    report_path = OUTPUT_DIR / "sales_report.md"
    lines = [
        "# Sample Sales Analysis Report", "",
        "> Learning dataset only; values are sample amounts, not financial advice.", "",
        "## Overview", "",
        f"- Orders analyzed: {summary['orders']}",
        f"- Units sold: {summary['units_sold']}",
        f"- Total sample revenue: {summary['total_revenue']:.2f}",
        f"- Average revenue per order: {summary['average_order_revenue']:.2f}",
        f"- Median revenue per order: {summary['median_order_revenue']:.2f}", "",
        "## Revenue by category", "", category_summary.to_markdown(index=False), "",
        "## Revenue by month", "", monthly_summary.to_markdown(index=False), "",
        "## Demo REST API", "",
        f"Retrieved {len(posts)} sample post records from JSONPlaceholder."
        if not posts.empty else "The sample API could not be reached; the local analysis still completed.", "",
        "See `sales_analysis.png` for charts.",
    ]
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    sales = load_and_clean_data()
    summary, category_summary, monthly_summary, region_summary = analyze_sales(sales)
    posts = fetch_demo_api_posts()
    create_charts(sales, category_summary, monthly_summary)
    report_path = write_report(summary, category_summary, monthly_summary, posts)
    category_summary.to_csv(OUTPUT_DIR / "category_summary.csv", index=False)
    region_summary.to_csv(OUTPUT_DIR / "region_summary.csv", index=False)
    print("Sales summary:")
    print(pd.Series(summary).to_string())
    print("\nSample API records:")
    print(posts.head().to_string(index=False) if not posts.empty else "No API records available.")
    print(f"\nReport saved to: {report_path}")
    print(f"Chart saved to: {OUTPUT_DIR / 'sales_analysis.png'}")


if __name__ == "__main__":
    main()
