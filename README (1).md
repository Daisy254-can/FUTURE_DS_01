# 📊 Business Sales Performance Analytics
### Future Interns — Data Science & Analytics Internship | Task 1

---

## 📌 Task Overview

This project analyzes business sales data to identify revenue trends, top-selling products, high-value categories, and regional performance. The goal is to generate actionable business insights from raw sales transactions.

---

## 🗂️ Repository Structure

```
FUTURE_DS_01/
├── task1_sales_analytics.py   # Main Python analysis script
├── task1_dashboard.png        # Final output dashboard
├── sales_data.csv             # Generated sales dataset (1000 transactions)
└── README.md                  # Project documentation
```

---

## 🛠️ Tools & Libraries Used

| Tool | Purpose |
|------|---------|
| Python 3 | Core programming language |
| Pandas | Data manipulation and aggregation |
| NumPy | Numerical operations and data generation |
| Matplotlib | Dashboard and chart creation |

---

## 📂 Dataset Description

A realistic sales dataset of **1,000 transactions** was generated covering the full year 2024.

| Column | Description |
|--------|-------------|
| `date` | Transaction date |
| `region` | Sales region (North, South, East, West, Central) |
| `category` | Product category (Electronics, Clothing, etc.) |
| `product` | Product name |
| `price` | Unit price ($) |
| `quantity` | Units sold |
| `revenue` | Total revenue for transaction |
| `month` | Month number |
| `quarter` | Quarter (Q1–Q4) |

---

## 🔍 Analysis Performed

- **Revenue Trend Analysis** — Monthly revenue tracked across all 12 months of 2024
- **Category Performance** — Revenue breakdown by product category (pie chart)
- **Top 10 Products** — Best-selling products ranked by total revenue
- **Regional Performance** — Revenue comparison across 5 regions
- **KPI Summary** — Total revenue, total orders, average order value, top region

---

## 📈 Key Insights & Recommendations

1. **Electronics** is the highest-revenue category — continue prioritizing stock and promotions
2. **Food & Beverage** has the lowest revenue — consider targeted discount campaigns
3. **Laptop** is the best-selling product overall — ensure consistent availability
4. **Central region** leads in sales — replicate its sales strategy in underperforming regions
5. **Q3** was the strongest quarter — plan inventory and staffing accordingly

---

## 🖥️ Dashboard Preview

![Sales Dashboard](task1_dashboard.png)

---

## ▶️ How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/FUTURE_DS_01.git
   cd FUTURE_DS_01
   ```

2. Install required libraries:
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

3. Run the script:
   ```bash
   python task1_sales_analytics.py
   ```

4. Output files generated:
   - `sales_data.csv` — the dataset
   - `task1_dashboard.png` — the visual dashboard

---

## 👤 Intern Details

- **Domain:** Data Science & Analytics
- **Track Code:** DS
- **Task:** Task 1 — Business Sales Performance Analytics
- **Organization:** Future Interns
- **LinkedIn:** [Future Interns](https://www.linkedin.com/company/future-interns/)

---

*Submitted as part of the Future Interns Data Science & Analytics Internship Program.*
