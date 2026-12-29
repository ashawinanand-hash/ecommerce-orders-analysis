# E-commerce Orders Analysis

Data analytics project by **Ashwin** (ABES B.Tech 2nd Year) analysing e-commerce orders, delivery performance, payment behaviour and product returns.

**Live demo:** <!-- Add GitHub Pages link here after deployment -->

> **Data note:** This project uses a clearly labelled **synthetic dataset** (6,000 orders, seed 42, 1 Jan – 31 Dec 2025) generated for academic purposes. No real customers or orders are represented, and the numbers demonstrate method and interpretation — they are not real market figures.

## Problem Statement
An e-commerce business needs one clear view of where revenue comes from (category, city), how customers pay, how long delivery takes, and which orders get returned — so it can plan inventory, logistics and return-reduction efforts. This project cleans and analyses 6,000 orders to answer those questions with KPIs, SQL queries, charts and an interactive dashboard.

## Key Findings (KPIs)
- **Total orders:** 6,000
- **Total revenue:** ₹24,068,994 (₹2.41 crore)
- **Average order value:** ₹4,011.5 (median ₹2,264 — high-value Electronics orders pull the average up)
- **Top category by revenue:** Electronics — ₹14,224,206 from 1,444 orders (59.10% of revenue)
- **Top city by revenue:** Delhi — ₹3,990,935 from 948 orders
- **Most-used payment method:** UPI — 2,252 orders (37.5%)
- **Return rate:** 10.25% (615 returned orders); highest in Fashion at 18.75%
- **Average delivery time:** 3.88 days; return rate jumps to 18.85% when delivery takes 7 days, vs 8.27% at 2 days
- **Peak month:** 2025-12 with 539 orders

## Tech Stack
- **Python** (pandas, matplotlib) — analysis, KPIs and charts
- **SQL** — 6 analytical queries in `sql/queries.sql`
- **HTML + Chart.js** — interactive dashboard (`index.html`), deployed on GitHub Pages

## Project Structure
```
ecommerce-orders-analysis/
├── index.html                  # Interactive dashboard (GitHub Pages)
├── README.md
├── requirements.txt
├── data/
│   └── ecommerce_orders.csv    # Synthetic dataset, 6,000 rows
├── src/
│   └── analysis.py             # KPI computation + charts
├── reports/
│   ├── kpis.json               # All computed KPIs
│   └── summary.csv             # Category summary table
├── visualizations/
│   ├── revenue_by_category.png
│   └── monthly_orders_and_revenue.png
└── sql/
    └── queries.sql             # 6 analytical SQL queries
```

## Dataset Columns
`order_id`, `order_date`, `city`, `category`, `payment_method`, `order_value` (₹), `delivery_days`, `returned` (1 = returned, 0 = kept)

## How to Run
```bash
pip install -r requirements.txt
python src/analysis.py
```
This regenerates `reports/kpis.json`, `reports/summary.csv` and both charts. Open `index.html` in a browser to view the dashboard.

## Insights & Recommendations
1. Electronics drives 59.10% of revenue — protect its stock and delivery speed first.
2. Fashion has the highest return rate (18.75%) — better size guides and product photos should cut returns.
3. Slow delivery (7+ days) roughly doubles the return rate — prioritise faster dispatch for at-risk orders.
4. UPI is the dominant payment method (37.5% of orders) — keep UPI checkout fast and reliable.
