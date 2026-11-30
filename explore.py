# Lab 13 - First DataFrame - Retail Sales Explorer
# Name: Yashvini Jamnadas
# ISM2411 - Fall 2026
#
# Self-Assessment
# 1. A boolean filter checks every row against a condition, like "region is
#    South," and marks each row True or False. Then it keeps only the True rows,
#    so you end up with just the data you asked for.
#
# 2. df["revenue"] gives you one column as a Series, basically a single list of
#    values. df[["revenue"]] gives you a DataFrame that happens to have one
#    column. It matters when the next step expects a table, like saving to CSV
#    with a header or joining with other columns, versus when you just want to
#    do math on the values, like .mean() or .sum().
#
# 3. Speed and repeatability. Pandas can filter, sort, and summarize 5,000 rows
#    (or 5 million) in a couple of lines, and when new data comes in I just
#    rerun the script instead of redoing every filter and formula by hand.

import pandas as pd

# Exercise 1: Load it
print("--- Exercise 1: Load it ---")
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# Exercise 2: Filter by region
print("\n--- Exercise 2: Filter by region ---")
south = df[df["region"] == "South"]
print(len(south))
print(south.head())


# Exercise 3: Top 5 by revenue
print("\n--- Exercise 3: Top 5 by revenue ---")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)
# The index values aren't 0-4 because sorting keeps each row's original index.


# Exercise 4: Two-condition filter
print("\n--- Exercise 4: Two-condition filter ---")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())


# Exercise 5: A new column
print("\n--- Exercise 5: A new column ---")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())


# Exercise 6: Unique values
print("\n--- Exercise 6: Unique values ---")
print(df["region"].unique())
print(df["region"].value_counts())


# Exercise 7: Select columns
print("\n--- Exercise 7: Select columns ---")
subset = df[["region", "product", "revenue"]]
print(subset.shape)
# Keeping only the columns I need uses less memory and keeps the analysis focused.


# Exercise 8: Save
print("\n--- Exercise 8: Save ---")
df.to_csv("data/explored.csv", index=False)
with open("data/explored.csv") as f:
    print("Saved data/explored.csv. Header row:")
    print(f.readline().strip())
