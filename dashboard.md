# Duka Electronics — Executive Sales Dashboard (H1 2026)

## Live Interactive Dashboard
- **Platform:** Google Looker Studio
- **Public Dashboard Link:** [Open Duka Electronics H1 2026 Sales Board Dashboard](https://datastudio.google.com/reporting/b2ce693f-661e-45a9-a05b-71c0c61b4ced/page/4vPFG)
- **Data Source:** `duka_sales.csv` (1,000 retail transactions across 5 branches, January–June 2026)

---

## Executive KPI Summary

| Metric | All Branches (H1 2026) | Nairobi Branch (Filtered) | Nairobi Share / Comparison |
| :--- | :---: | :---: | :---: |
| **Total Revenue (KES)** | **78,004,500** | **31,386,500** | **40.2%** of total revenue |
| **Total Orders** | **1,000** | **386** | **38.6%** of total orders |
| **Average Order Value (KES)** | **78,004.50** | **81,312.18** | **+4.2%** above company average |
| **Total Units Sold** | **2,504** | **974** | **38.9%** of total units sold |

---

## Dashboard Architecture & Visual Components

1. **Top Control Bar (Interactive Slicers):**
   - **Date Range Control (`Order Date`):** Enables dynamic filtering across H1 2026 (Jan–Jun 2026).
   - **Branch Drop-Down (`branch`):** Filters all KPIs and charts across Nairobi, Mombasa, Nakuru, Kisumu, and Eldoret.
   - **Product Drop-Down (`product`):** Isolates product-line performance across Laptop, Smartphone, Tablet, Monitor, and Headphones.
2. **Executive Scorecards (KPI Row):**
   - Displays **Total Revenue (`SUM revenue`)**, **Total Orders (`CTD order_id`)**, **Average Order Value (`AVG revenue`)**, and **Total Units Sold (`SUM quantity`)**.
3. **Monthly Revenue Trend (Time Series):**
   - Tracks monthly gross revenue (`SUM revenue`) grouped by `Order Date (Year Month)` from **Jan 2026** through **Jun 2026**.
4. **Product & Regional Breakdowns (Bar Charts):**
   - **Revenue by Product:** Ranks product categories descending by revenue (**Laptop** leads, followed by **Smartphone**, **Tablet**, **Monitor**, and **Headphones**).
   - **Revenue by Branch:** Ranks branch locations descending by revenue (**Nairobi** leads regional revenue generation).

---

## Dashboard Screenshots

### 1. Full Executive Overview (Unfiltered — All Branches)
![Duka Electronics H1 2026 Dashboard Overview](figures/dashboard_overview.png)

### 2. Interactive Branch Drill-Down (Filtered — Nairobi Branch)
![Duka Electronics H1 2026 Dashboard Filtered to Nairobi](figures/dashboard_filtered.png)

---

## Key Board Takeaways from Dashboard Exploration
- **Nairobi Anchors Revenue & Basket Size:** Nairobi generates **KES 31,386,500** across **386 orders** (40.2% of company revenue) and achieves a higher Average Order Value (**KES 81,312.18**) than the company-wide average (**KES 78,004.50**).
- **High-Ticket Hardware Drives Top-Line Performance:** Laptops and Smartphones account for the largest share of revenue both company-wide and within the Nairobi flagship branch.
- **Seasonal dip in April (Nairobi):** Filtering to Nairobi highlights a noticeable dip in April 2026 revenue (~KES 3.8M) followed by a strong rebound in May and June 2026 (~KES 5.6M–5.8M), warranting targeted Q2 promotional campaigns.
