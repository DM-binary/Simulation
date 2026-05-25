# Simulating an e-commerce dataset pipeline
import pandas as pd
import numpy as np

np.random.seed(0)
n = 1000
df = pd.DataFrame({
    'order_id'   : range(n),
    'customer_id': np.random.randint(100, 500, n),
    'product'    : np.random.choice(['Phone','Laptop','Tablet','Watch'], n),
    'city'       : np.random.choice(['Mumbai','Delhi','Kolkata','Chennai'], n),
    'revenue'    : np.random.uniform(500, 80000, n),
    'units'      : np.random.randint(1, 10, n),
    'returned'   : np.random.choice([True, False], n, p=[0.12, 0.88])
})

# KPI Dashboard
kpis = df.groupby('product').agg(
    Total_Revenue = ('revenue', 'sum'),
    Avg_Order     = ('revenue', 'mean'),
    Return_Rate   = ('returned', 'mean'),
    Units_Sold    = ('units', 'sum')
).sort_values('Total_Revenue', ascending=False)

# Customer segmentation (RFM-style)
top_customers = (df[~df['returned']]
                   .groupby('customer_id')['revenue']
                   .sum()
                   .nlargest(10))
print(kpis)
print(top_customers)
