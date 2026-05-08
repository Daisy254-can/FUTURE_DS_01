"""
FUTURE INTERNS - Task 1: Business Sales Performance Analytics
Repository: FUTURE_DS_01
Author: Data Science & Analytics Intern

WHAT THIS SCRIPT DOES:
- Generates realistic sample sales data (1000 transactions)
- Cleans and prepares the data
- Analyzes revenue trends, top products, categories, and regional performance
- Produces a multi-panel dashboard saved as an image
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────────────────
# STEP 1: GENERATE SAMPLE DATA
# ─────────────────────────────────────────────────────────
# We create fake but realistic sales data so you can run
# this script without needing a real dataset.
# In a real project, you would load a CSV file instead.

np.random.seed(42)  # Makes random numbers reproducible

n = 1000  # Number of sales transactions

regions    = ['North', 'South', 'East', 'West', 'Central']
categories = ['Electronics', 'Clothing', 'Food & Beverage', 'Home & Garden', 'Sports']
products   = {
    'Electronics':      ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Smart Watch'],
    'Clothing':         ['T-Shirt', 'Jeans', 'Jacket', 'Dress', 'Sneakers'],
    'Food & Beverage':  ['Coffee Beans', 'Protein Shake', 'Snack Pack', 'Energy Drink', 'Tea Set'],
    'Home & Garden':    ['Plant Pot', 'LED Lamp', 'Cushion Set', 'Wall Art', 'Storage Box'],
    'Sports':           ['Yoga Mat', 'Dumbbells', 'Running Shoes', 'Water Bottle', 'Jump Rope'],
}

# Build the dataset row by row
rows = []
dates = pd.date_range('2024-01-01', '2024-12-31', periods=n)

for i in range(n):
    cat     = np.random.choice(categories)
    product = np.random.choice(products[cat])
    region  = np.random.choice(regions)

    # Price depends on category so data looks realistic
    base_prices = {
        'Electronics': 300, 'Clothing': 60,
        'Food & Beverage': 25, 'Home & Garden': 45, 'Sports': 80
    }
    price    = round(base_prices[cat] * np.random.uniform(0.7, 1.5), 2)
    quantity = np.random.randint(1, 6)
    revenue  = round(price * quantity, 2)

    rows.append({
        'date': dates[i], 'region': region, 'category': cat,
        'product': product, 'price': price,
        'quantity': quantity, 'revenue': revenue
    })

df = pd.DataFrame(rows)
df['month']   = df['date'].dt.month
df['month_name'] = df['date'].dt.strftime('%b')
df['quarter'] = df['date'].dt.quarter

# Save the raw data so you can upload it to GitHub too
df.to_csv('sales_data.csv', index=False)
print("✅ Sample data generated:", df.shape)
print(df.head(3))

# ─────────────────────────────────────────────────────────
# STEP 2: KEY PERFORMANCE INDICATORS (KPIs)
# ─────────────────────────────────────────────────────────
total_revenue  = df['revenue'].sum()
total_orders   = len(df)
avg_order_val  = df['revenue'].mean()
top_region     = df.groupby('region')['revenue'].sum().idxmax()

print(f"\n📊 KPI SUMMARY")
print(f"   Total Revenue  : ${total_revenue:,.2f}")
print(f"   Total Orders   : {total_orders:,}")
print(f"   Avg Order Value: ${avg_order_val:.2f}")
print(f"   Top Region     : {top_region}")

# ─────────────────────────────────────────────────────────
# STEP 3: AGGREGATIONS FOR CHARTS
# ─────────────────────────────────────────────────────────
monthly_rev  = df.groupby(['month','month_name'])['revenue'].sum().reset_index().sort_values('month')
category_rev = df.groupby('category')['revenue'].sum().sort_values(ascending=False)
region_rev   = df.groupby('region')['revenue'].sum().sort_values(ascending=False)
top_products = df.groupby('product')['revenue'].sum().sort_values(ascending=False).head(10)
quarterly    = df.groupby('quarter')['revenue'].sum()

# ─────────────────────────────────────────────────────────
# STEP 4: BUILD THE DASHBOARD
# ─────────────────────────────────────────────────────────
PURPLE = '#5C2D91'
GOLD   = '#F5C518'
colors_cat = ['#5C2D91','#7B4FBF','#9B72D9','#BBA0E8','#D9CAEF']
colors_reg = ['#F5C518','#E0A800','#C98A00','#B37000','#9D5E00']

fig = plt.figure(figsize=(20, 16))
fig.patch.set_facecolor('#0F0F1A')

gs = gridspec.GridSpec(3, 3, figure=fig, hspace=0.45, wspace=0.35)

# ── KPI BOXES (top row) ──────────────────────────────────
kpis = [
    ("💰 Total Revenue",    f"${total_revenue:,.0f}",  '#5C2D91'),
    ("🛒 Total Orders",     f"{total_orders:,}",        '#7B4FBF'),
    ("📦 Avg Order Value",  f"${avg_order_val:.2f}",   '#9B72D9'),
]
for idx, (label, value, color) in enumerate(kpis):
    ax = fig.add_subplot(gs[0, idx])
    ax.set_facecolor(color)
    ax.set_xlim(0,1); ax.set_ylim(0,1)
    ax.axis('off')
    ax.text(0.5, 0.65, value, ha='center', va='center',
            fontsize=26, fontweight='bold', color='white')
    ax.text(0.5, 0.25, label, ha='center', va='center',
            fontsize=13, color='#E0D0FF')

# ── CHART 1: Monthly Revenue Trend ───────────────────────
ax1 = fig.add_subplot(gs[1, :2])
ax1.set_facecolor('#1A1A2E')
ax1.plot(monthly_rev['month_name'], monthly_rev['revenue'],
         color=GOLD, linewidth=2.5, marker='o', markersize=7)
ax1.fill_between(range(len(monthly_rev)), monthly_rev['revenue'],
                 alpha=0.2, color=GOLD)
ax1.set_xticks(range(len(monthly_rev)))
ax1.set_xticklabels(monthly_rev['month_name'], color='white', fontsize=10)
ax1.set_title('📈 Monthly Revenue Trend (2024)', color='white', fontsize=13, pad=10)
ax1.tick_params(colors='white'); ax1.yaxis.set_tick_params(labelcolor='white')
ax1.spines[:].set_color('#333355')
ax1.set_facecolor('#1A1A2E')
for spine in ax1.spines.values(): spine.set_color('#333355')

# ── CHART 2: Revenue by Category (pie) ───────────────────
ax2 = fig.add_subplot(gs[1, 2])
ax2.set_facecolor('#1A1A2E')
wedges, texts, autotexts = ax2.pie(
    category_rev.values, labels=category_rev.index,
    colors=colors_cat, autopct='%1.1f%%',
    textprops={'color':'white','fontsize':8}, startangle=90)
for at in autotexts: at.set_color('white')
ax2.set_title('🏷️ Revenue by Category', color='white', fontsize=13, pad=10)

# ── CHART 3: Top 10 Products ──────────────────────────────
ax3 = fig.add_subplot(gs[2, :2])
ax3.set_facecolor('#1A1A2E')
bars = ax3.barh(top_products.index[::-1], top_products.values[::-1],
                color=colors_cat * 2, edgecolor='none', height=0.6)
ax3.set_title('🏆 Top 10 Products by Revenue', color='white', fontsize=13, pad=10)
ax3.tick_params(colors='white', labelsize=9)
ax3.set_xlabel('Revenue ($)', color='white', fontsize=10)
for spine in ax3.spines.values(): spine.set_color('#333355')
# Add value labels
for bar in bars:
    ax3.text(bar.get_width() + 200, bar.get_y() + bar.get_height()/2,
             f'${bar.get_width():,.0f}', va='center', color='white', fontsize=8)

# ── CHART 4: Regional Revenue (bar) ──────────────────────
ax4 = fig.add_subplot(gs[2, 2])
ax4.set_facecolor('#1A1A2E')
ax4.bar(region_rev.index, region_rev.values, color=colors_reg, edgecolor='none')
ax4.set_title('🌍 Revenue by Region', color='white', fontsize=13, pad=10)
ax4.tick_params(colors='white', labelsize=9)
ax4.set_ylabel('Revenue ($)', color='white', fontsize=10)
for spine in ax4.spines.values(): spine.set_color('#333355')
for i, (reg, val) in enumerate(zip(region_rev.index, region_rev.values)):
    ax4.text(i, val + 500, f'${val:,.0f}', ha='center', color='white', fontsize=8)

# ── TITLE ─────────────────────────────────────────────────
fig.suptitle('Business Sales Performance Dashboard — Future Interns DS Task 1',
             fontsize=16, color='white', fontweight='bold', y=0.98)

plt.savefig('task1_dashboard.png', dpi=150,
            bbox_inches='tight', facecolor='#0F0F1A')
print("\n✅ Dashboard saved: task1_dashboard.png")

# ─────────────────────────────────────────────────────────
# STEP 5: ACTIONABLE INSIGHTS (print to console)
# ─────────────────────────────────────────────────────────
print("\n" + "="*55)
print("📋 KEY INSIGHTS & RECOMMENDATIONS")
print("="*55)
top_cat = category_rev.idxmax()
low_cat = category_rev.idxmin()
top_prod = top_products.index[0]
print(f"1. {top_cat} is the highest-revenue category.")
print(f"2. {low_cat} has the lowest revenue — consider promotions.")
print(f"3. '{top_prod}' is the best-selling product overall.")
print(f"4. {top_region} region leads in sales — replicate strategy elsewhere.")
print(f"5. Q{quarterly.idxmax()} was the strongest quarter — plan inventory accordingly.")