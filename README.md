# Enterprise Sales & Revenue Optimization Pipeline 📊

[![Pipeline & Data Contract CI](https://github.com/sudo-khan/enterprise-sales-analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/sudo-khan/enterprise-sales-analytics/actions/workflows/ci.yml)

## Overview
A production-grade analytics engineering data warehouse modeling **50,000** B2B SaaS sales transactions across multi-regional enterprise tiers. Built to maintain consistent KPI governance, track month-over-month (MoM) revenue trajectory, monitor gross margin compression in basis points (bps), and evaluate sales representative quota attainment.

## Visualizations
![Enterprise Revenue Metrics](enterprise_revenue_metrics.png)

## Architecture & Data Flow
1. **Raw Ingestion & Synthetic Generation (`src/generate_enterprise_data.py`):** Multi-table relational data generator simulating 500 enterprise customers, 5 SaaS product suites, 5 regional sales reps, and 50,000 transactional order events.
2. **Pre-Load Data Contract (`tests/test_sales_data.py`):** Pytest assertion suite validating primary/foreign key referential integrity, null thresholds, and revenue/quantity bounds before warehouse loading.
3. **Data Warehousing (`sql/schema.sql`):** PostgreSQL star-schema dimensional modeling (`dim_customers`, `dim_products`, `dim_sales_reps`, `fact_sales_orders`) with B-tree indexing on foreign keys and timestamps.
4. **Semantic & Metrics Layer (`sql/analytics_models.sql`):** Modular SQL models utilizing CTEs, `LAG()` / `DENSE_RANK()` window functions, and dynamic margin health flags (`ALERT: Margin Compression` when MoM delta < -300 bps, `High Growth` when MoM revenue > +15%).
5. **Visual Intelligence (`src/visualize_revenue.py`):** Executive visualization tracking monthly revenue trajectory across customer tiers and gross margin realization across industry verticals.

## Key Insights
* **Margin Compression Monitoring:** Flags customer tiers experiencing more than **300 bps** month-over-month gross margin contraction, isolating discount-heavy periods.
* **Tier & Product Mix:** Tracks net revenue contribution across Enterprise, Mid-Market, and SMB cohorts alongside regional sales representative quota attainment.

## Tech Stack
* **Language:** Python 3.10+ (Pandas, NumPy, Matplotlib, Seaborn)
* **Database:** PostgreSQL (Star schema DDL, CTEs, Window Functions)
* **Quality & CI:** Pytest, GitHub Actions

## Repository Structure
```text
.
├── .github/workflows/ci.yml          # Automated pipeline & pytest CI
├── data/
│   ├── dim_customers.csv             # 500 multi-region B2B accounts
│   ├── dim_products.csv              # SaaS product catalog & unit costs
│   ├── dim_sales_reps.csv            # Regional sales rep quotas
│   └── fact_sales_orders.csv         # 50,000 sales transactions
├── sql/
│   ├── schema.sql                    # PostgreSQL star-schema DDL & indexes
│   └── analytics_models.sql          # MoM growth, bps margin alerts & quota SQL
├── src/
│   ├── generate_enterprise_data.py   # Relational B2B dataset generator
│   └── visualize_revenue.py          # Executive revenue & margin visualizer
├── tests/
│   └── test_sales_data.py            # Pytest pre-load data contracts
├── enterprise_revenue_metrics.png    # Revenue & margin dashboard output
├── requirements.txt
└── README.md
```

## How to Run Locally
```bash
git clone https://github.com/sudo-khan/enterprise-sales-analytics.git
cd enterprise-sales-analytics
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 1. Generate synthetic star-schema tables and render charts
python src/generate_enterprise_data.py
python src/visualize_revenue.py

# 2. Run data-contract tests
pytest -v
```
