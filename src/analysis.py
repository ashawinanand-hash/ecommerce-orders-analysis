"""E-commerce Orders Analysis.

Reads data/ecommerce_orders.csv (synthetic dataset, seed 42), computes KPIs
by category, city, payment method, delivery time and returns, and writes:
  - reports/kpis.json
  - reports/summary.csv
  - visualizations/revenue_by_category.png
  - visualizations/monthly_orders_and_revenue.png

Run from the project root:  python src/analysis.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "ecommerce_orders.csv"


def group_stats(df, column):
    """Orders, revenue, avg order value and return rate for a dimension."""
    g = df.groupby(column).agg(
        orders=("order_id", "count"),
        revenue=("order_value", "sum"),
        avg_order_value=("order_value", "mean"),
        return_rate_pct=("returned", lambda s: s.mean() * 100),
    ).sort_values("revenue", ascending=False)
    return {
        str(k): {
            "orders": int(r.orders),
            "revenue": int(r.revenue),
            "avg_order_value": round(float(r.avg_order_value), 2),
            "return_rate_pct": round(float(r.return_rate_pct), 2),
        }
        for k, r in g.iterrows()
    }


def main():
    df = pd.read_csv(DATA, parse_dates=["order_date"])
    assert df["order_id"].is_unique, "duplicate order_id found"
    assert df.isna().sum().sum() == 0, "missing values found"

    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    monthly = df.groupby("month").agg(
        orders=("order_id", "count"), revenue=("order_value", "sum")
    )
    delivery = df.groupby("delivery_days").agg(
        orders=("order_id", "count"),
        return_rate_pct=("returned", lambda s: s.mean() * 100),
    )

    by_category = group_stats(df, "category")
    by_city = group_stats(df, "city")
    by_payment = group_stats(df, "payment_method")

    kpis = {
        "dataset": "Synthetic e-commerce orders (seed 42), 2025-01-01 to 2025-12-31",
        "total_orders": int(len(df)),
        "total_revenue": int(df["order_value"].sum()),
        "avg_order_value": round(float(df["order_value"].mean()), 2),
        "median_order_value": float(df["order_value"].median()),
        "return_rate_pct": round(float(df["returned"].mean() * 100), 2),
        "returned_orders": int(df["returned"].sum()),
        "avg_delivery_days": round(float(df["delivery_days"].mean()), 2),
        "top_category_by_revenue": max(by_category, key=lambda k: by_category[k]["revenue"]),
        "top_city_by_revenue": max(by_city, key=lambda k: by_city[k]["revenue"]),
        "top_payment_method": max(by_payment, key=lambda k: by_payment[k]["orders"]),
        "peak_month_by_orders": str(monthly["orders"].idxmax()),
        "peak_month_orders": int(monthly["orders"].max()),
        "by_category": by_category,
        "by_city": by_city,
        "by_payment_method": by_payment,
        "monthly": {
            m: {"orders": int(r.orders), "revenue": int(r.revenue)}
            for m, r in monthly.iterrows()
        },
        "return_rate_by_delivery_days": {
            str(int(d)): {
                "orders": int(r.orders),
                "return_rate_pct": round(float(r.return_rate_pct), 2),
            }
            for d, r in delivery.iterrows()
        },
    }

    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "visualizations").mkdir(exist_ok=True)
    with open(ROOT / "reports" / "kpis.json", "w") as f:
        json.dump(kpis, f, indent=2)

    summary = pd.DataFrame(by_category).T.reset_index().rename(
        columns={"index": "category"}
    )
    summary["revenue_share_pct"] = (
        summary["revenue"] / summary["revenue"].sum() * 100
    ).round(2)
    summary.to_csv(ROOT / "reports" / "summary.csv", index=False)

    # Chart 1: revenue and return rate by category
    cats = list(by_category.keys())
    revenue_lakh = [by_category[c]["revenue"] / 1e5 for c in cats]
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(cats, revenue_lakh, color="#2563eb")
    ax.bar_label(bars, fmt="%.1f", padding=3, fontsize=9)
    ax.set_ylabel("Revenue (₹ lakh)")
    ax.set_title("Revenue by Category (synthetic data, 2025)")
    plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(ROOT / "visualizations" / "revenue_by_category.png", dpi=150)
    plt.close(fig)

    # Chart 2: monthly orders and revenue
    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.plot(monthly.index, monthly["orders"], marker="o", color="#2563eb",
             label="Orders")
    ax1.set_ylabel("Orders", color="#2563eb")
    ax2 = ax1.twinx()
    ax2.plot(monthly.index, monthly["revenue"] / 1e5, marker="s",
             color="#e76f51", label="Revenue (₹ lakh)")
    ax2.set_ylabel("Revenue (₹ lakh)", color="#e76f51")
    ax1.set_title("Monthly Orders and Revenue, 2025 (synthetic data)")
    plt.setp(ax1.get_xticklabels(), rotation=35, ha="right")
    fig.tight_layout()
    fig.savefig(ROOT / "visualizations" / "monthly_orders_and_revenue.png", dpi=150)
    plt.close(fig)

    print(f"Orders: {kpis['total_orders']}  Revenue: ₹{kpis['total_revenue']:,}")
    print(f"Avg order value: ₹{kpis['avg_order_value']:,.2f}  "
          f"Return rate: {kpis['return_rate_pct']}%  "
          f"Avg delivery: {kpis['avg_delivery_days']} days")
    print("Wrote reports/kpis.json, reports/summary.csv and 2 charts.")


if __name__ == "__main__":
    main()
