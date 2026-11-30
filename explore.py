explore.py
# Self-assessment 1: A boolean filter checks a condition for each row and keeps the rows where the condition is True. For example, filtering by region keeps the sales rows whose region matches the chosen value.
# Self-assessment 2: df["revenue"] is a one-dimensional Series, while df[["revenue"]] is a two-dimensional DataFrame with one column. The distinction matters when another operation expects a Series or when I want to keep a table shape.
# Self-assessment 3: I would choose pandas when I need to repeat the same cleanup and analysis steps across many rows or files. It makes that workflow easier to automate and reproduce than doing each step manually in Excel.

import pandas as pd


# Exercise 1:
print("Exercise 1: Load and inspect the data")
df = pd.read_csv("data/retail_sales.csv")
print("First five rows:")
print(df.head())
print("\nShape:")
print(df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nData types:")
print(df.dtypes)


# Exercise 2:
print("\nExercise 2: Filter by region")
south = df[df["region"] == "South"]
print("Number of South rows:", len(south))
print(south.head())


# Exercise 3:
print("\nExercise 3: Top five sales by revenue")
top_five = df.sort_values("revenue", ascending=False).head(5)
print(top_five)


# Exercise 4:
print("\nExercise 4: South sales with revenue above $1,000")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("Number of matching rows:", len(big_south))
print(big_south.head())


# Exercise 5:
print("\nExercise 5: Add revenue per unit")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean revenue per unit:", df["per_unit"].mean())


# Exercise 6:
print("\nExercise 6: Unique regions and counts")
print(df["region"].unique())
print(df["region"].value_counts())


# Exercise 7:
print("\nExercise 7: Select columns")
region_product_revenue = df[["region", "product", "revenue"]]
print("Selected DataFrame shape:", region_product_revenue.shape)


# Exercise 8:
print("\nExercise 8: Save explored data")
df.to_csv("data/explored.csv", index=False)
print("Saved data/explored.csv")