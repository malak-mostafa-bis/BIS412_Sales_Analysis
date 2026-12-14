# Egypt E-Commerce Sales Analysis (2025)

BIS412 – Project 1 practice task: analyzing an online store's 2025 sales with Python, and visualizing the same dataset in Power BI.

## Dataset
`data/egypt_ecommerce_sales_2025.csv`: 1,500 orders, 15 columns.

| Column | Description |
|---|---|
| Order ID, Order Date | Order identifier and date (Jan–Dec 2025) |
| Customer City | Cairo, Giza, Alexandria, Mansoura, Tanta, Asyut, Port Said |
| Category, Product | 5 categories, 20 products |
| Quantity, Unit Price (EGP), Discount | Order details |
| Sales, Cost, Profit (EGP) | Financial values |
| Payment Method, Sales Channel | How and where the customer ordered |
| Delivery Days, Customer Rating | Delivery time (days) and rating (1–5) |

> The data is a generated sample dataset (see `generate_data.py`), created for practicing analysis and visualization.

## Project Structure
```
├── data/egypt_ecommerce_sales_2025.csv   # dataset
├── generate_data.py                      # script that generated the dataset
├── analysis.py                           # KPIs + charts
├── charts/                               # output charts (PNG)
├── BIS412_Sales_Dashboard.pbix           # Power BI dashboard
├── requirements.txt
└── README.md
```

## Installation
```bash
pip install -r requirements.txt
```

## Run
```bash
python analysis.py
```
This prints the KPIs to the terminal and saves 5 charts in `charts/`.

## Key Findings
- **Total sales:** 4.26M EGP from 1,500 orders (avg. order ≈ 2,843 EGP), profit margin ≈ 15%.
- **Seasonality:** sales peak in **November** (Black Friday) and March (Ramadan); January–February are the weakest months.
- **Electronics** brings the most sales but a low margin; **Fashion and Beauty** bring more profit than their sales share suggests.
- **Cairo** is the biggest market, followed by Giza and Alexandria.
- **Cash on Delivery** is still the most used payment method.
- Longer delivery times come with **lower customer ratings**.

## Tools
Python (pandas, matplotlib) · Power BI · Git & GitHub
