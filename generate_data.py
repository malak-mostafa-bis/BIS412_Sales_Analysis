"""Generate a sample e-commerce sales dataset (Egypt, 2025) for practice."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(412)
N = 1500

products = {
    "Electronics": [("Smartphone", 9500), ("Headphones", 1200), ("Smartwatch", 3200), ("Power Bank", 650)],
    "Fashion": [("T-Shirt", 350), ("Jeans", 900), ("Sneakers", 1800), ("Hoodie", 1100)],
    "Home": [("Blender", 1500), ("Bed Sheets", 800), ("Desk Lamp", 450), ("Coffee Maker", 2600)],
    "Beauty": [("Perfume", 1400), ("Skincare Set", 950), ("Hair Dryer", 1300), ("Makeup Kit", 700)],
    "Books": [("Novel", 180), ("Notebook Pack", 120), ("Self-Help Book", 220), ("Textbook", 450)],
}
margin = {"Electronics": 0.12, "Fashion": 0.35, "Home": 0.22, "Beauty": 0.40, "Books": 0.25}
cities = ["Cairo", "Giza", "Alexandria", "Mansoura", "Tanta", "Asyut", "Port Said"]
city_w = [0.34, 0.20, 0.17, 0.09, 0.08, 0.06, 0.06]
cat_w = [0.22, 0.30, 0.18, 0.18, 0.12]
payments = ["Cash on Delivery", "Credit Card", "Mobile Wallet", "InstaPay"]
pay_w = [0.45, 0.25, 0.18, 0.12]
channels = ["Website", "Mobile App", "Instagram", "Facebook"]
chan_w = [0.30, 0.35, 0.20, 0.15]

# more orders toward end of year (seasonality: Ramadan ~Mar, Black Friday Nov, Dec)
month_w = np.array([6, 6, 9, 7, 7, 7, 8, 8, 8, 9, 13, 12], dtype=float)
month_w /= month_w.sum()

rows = []
for i in range(N):
    m = rng.choice(12, p=month_w) + 1
    day = rng.integers(1, 29)
    cat = rng.choice(list(products), p=cat_w)
    prod, base = products[cat][rng.integers(4)]
    price = round(base * rng.uniform(0.9, 1.1), 2)
    qty = int(rng.choice([1, 1, 1, 2, 2, 3, 4]))
    disc = float(rng.choice([0, 0, 0, 0.05, 0.10, 0.15, 0.20]))
    sales = round(price * qty * (1 - disc), 2)
    cost = round(price * qty * (1 - margin[cat]), 2)
    city = rng.choice(cities, p=city_w)
    delivery = int(rng.integers(1, 4) if city in ("Cairo", "Giza") else rng.integers(2, 8))
    rating = int(np.clip(round(rng.normal(4.4 - 0.15 * max(0, delivery - 3), 0.7)), 1, 5))
    rows.append({
        "Order ID": f"ORD-{10001 + i}",
        "Order Date": pd.Timestamp(2025, m, day).date(),
        "Customer City": city,
        "Category": cat,
        "Product": prod,
        "Quantity": qty,
        "Unit Price (EGP)": price,
        "Discount": disc,
        "Sales (EGP)": sales,
        "Cost (EGP)": cost,
        "Profit (EGP)": round(sales - cost, 2),
        "Payment Method": rng.choice(payments, p=pay_w),
        "Sales Channel": rng.choice(channels, p=chan_w),
        "Delivery Days": delivery,
        "Customer Rating": rating,
    })

df = pd.DataFrame(rows).sort_values("Order Date").reset_index(drop=True)
df.to_csv("data/egypt_ecommerce_sales_2025.csv", index=False)
print(f"Saved {len(df)} rows")
