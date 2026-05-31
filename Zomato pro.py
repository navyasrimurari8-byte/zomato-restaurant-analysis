import pandas as pd
import numpy as np
useful_cols = ['name', 'online_order', 'book_table', 'rate', 'votes','location', 'rest_type', 'dish_liked', 'cuisines','approx_cost(for two people)', 'listed_in(type)', 'listed_in(city)']
df = pd.read_excel("zomato.xlsx", usecols=useful_cols, engine='openpyxl')
print("Loaded! Shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())
df.drop_duplicates(inplace=True)
df.dropna(subset=['name', 'location', 'cuisines'], inplace=True)
print("\nAfter removing duplicates & missing rows:", df.shape)
df['rate'] = df['rate'].astype(str).str.replace('/5', '', regex=False).str.strip()
df['rate'] = df['rate'].replace({'nan': np.nan, 'NEW': np.nan, '-': np.nan})
df['rate'] = pd.to_numeric(df['rate'], errors='coerce')
df['rate'].fillna(df['rate'].median(), inplace=True)
df['rate'] = df['rate'].round(2)
print("\nRate column fixed! Sample:", df['rate'].head().tolist())
df['approx_cost(for two people)'] = df['approx_cost(for two people)'].astype(str).str.replace(',', '', regex=False)
df['approx_cost(for two people)'] = pd.to_numeric(df['approx_cost(for two people)'], errors='coerce')
df['approx_cost(for two people)'].fillna(df['approx_cost(for two people)'].median(), inplace=True)
df.rename(columns={'approx_cost(for two people)': 'cost_for_two'}, inplace=True)
print("Cost column fixed! Sample:", df['cost_for_two'].head().tolist())
for col in ['location', 'rest_type', 'cuisines']:
    df[col] = df[col].astype(str).str.strip().str.title()
df['online_order'] = df['online_order'].astype(str).str.strip().str.title()
df['book_table']   = df['book_table'].astype(str).str.strip().str.title()
print("\nonline_order values:", df['online_order'].unique())
df = df[df['online_order'].isin(['Yes', 'No'])]
df = df[df['book_table'].isin(['Yes', 'No'])]
print("After removing corrupted rows:", df.shape)
df['cost_category'] = pd.cut(df['cost_for_two'],bins=[0, 300, 600, 1200, 99999],labels=['Budget', 'Moderate', 'Premium', 'Luxury'])
print("\nCost categories:\n", df['cost_category'].value_counts())
df.to_csv("zomato_cleaned.csv", index=False)
print("\n DONE! Saved as zomato_cleaned.csv")
print("Final rows:", len(df))
