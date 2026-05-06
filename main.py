import pandas as pd
df = pd.read_csv("messy_ecommerce_sales_data.csv")
df.info()
df.isnull().sum()
df.columns = df.columns.str.lower().str.replace("_", "")
print(df.columns)
df['orderdate'] = pd.to_datetime(df['orderdate'], errors='coerce')
print(df['orderdate'])
df['price'] = pd.to_numeric(df['price'], errors='coerce')
df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
df['total'] = pd.to_numeric(df['total'], errors='coerce')
df = df.dropna()
df['payment'] = df['payment'].fillna("Unknown")
df['status'] = df['status'].fillna("Pending")
df['total'] = df['total'].fillna(df['price'] * df['quantity'])
df = df.drop_duplicates(subset='order_id')
df = df[df['quantity'] > 0]
df = df[df['price'] > 0]
df['total'] = df['price'] * df['quantity']
df['category'] = df['category'].str.lower().str.strip()
df['payment'] = df['payment'].str.lower().str.strip()
df['status'] = df['status'].str.lower().str.strip()
df.to_csv("cleaned_data.csv", index=False)
