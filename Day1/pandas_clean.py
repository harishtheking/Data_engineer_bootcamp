#!/usr/bin/env python3
import pandas as pd

# Step 1: Load the CSV we just created
df = pd.read_csv("output.csv")

# Step 2: Filter only people with Python skill
df_filtered = df[df["skills"].str.contains("Python")]

# Step 3: Save new cleaned file
df_filtered.to_csv("filtered_output.csv", index=False)

print("✅ Filtered data saved to filtered_output.csv")

