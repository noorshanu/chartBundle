#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the data from the Excel file
df = pd.read_excel('assets/sheet/seciit.xlsx')

# Clean column names (remove extra quotes if any)
df.columns = df.columns.str.strip().str.strip("'")

print("Data loaded:")
print(df.head())
print(f"\nShape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# Get the column names
year_col = df.columns[0]  # First column is year
total_strength_col = df.columns[1]  # Second column is in-position total strength
sanctioned_col = df.columns[2]  # Third column is sanctioned strength

print(f"\nUsing columns:")
print(f"Year: {year_col}")
print(f"Total Strength: {total_strength_col}")
print(f"Sanctioned Strength: {sanctioned_col}")

# Convert strength columns to numeric, handling any non-numeric values
df[total_strength_col] = pd.to_numeric(df[total_strength_col], errors='coerce')
df[sanctioned_col] = pd.to_numeric(df[sanctioned_col], errors='coerce')

# Remove any NaN values
df_clean = df.dropna()

print(f"\nData after cleaning:")
print(f"Shape: {df_clean.shape}")
print(f"Missing values in '{total_strength_col}': {df_clean[total_strength_col].isna().sum()}")
print(f"Missing values in '{sanctioned_col}': {df_clean[sanctioned_col].isna().sum()}")

# Create the line plot
plt.figure(figsize=(14, 8))

# Create a custom dark color palette
colors = ['#1f77b4', '#d62728']  # Blue for total strength, Red for sanctioned strength

# Plot the two lines
plt.plot(df_clean[year_col], df_clean[total_strength_col], 
         marker='o', linewidth=3, markersize=8, 
         label=total_strength_col, color=colors[0], alpha=0.9)

plt.plot(df_clean[year_col], df_clean[sanctioned_col], 
         marker='s', linewidth=3, markersize=8, 
         label=sanctioned_col, color=colors[1], alpha=0.9)

# Customize the plot
plt.xlabel('Year', fontsize=14, fontweight='bold')
plt.ylabel('Faculty Strength', fontsize=14, fontweight='bold')
plt.title('Trends of In-position Total Faculty Strength and Sanctioned Strength', fontsize=16, fontweight='bold')
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)

# Set x-axis to show all years
plt.xticks(df_clean[year_col], rotation=45)

# Set y-axis with 500-unit intervals as requested
max_value = max(df_clean[total_strength_col].max(), df_clean[sanctioned_col].max())
y_max = ((max_value // 500) + 1) * 500
plt.ylim(bottom=0, top=y_max)
plt.yticks(range(0, int(y_max) + 1, 500))

# Add value labels on points for better readability
for i, row in df_clean.iterrows():
    # Add labels for total strength
    plt.annotate(f"{row[total_strength_col]:,}", 
                (row[year_col], row[total_strength_col]), 
                textcoords="offset points", 
                xytext=(0,10), 
                ha='center', 
                fontsize=9,
                color=colors[0])
    
    # Add labels for sanctioned strength
    plt.annotate(f"{row[sanctioned_col]:,}", 
                (row[year_col], row[sanctioned_col]), 
                textcoords="offset points", 
                xytext=(0,-15), 
                ha='center', 
                fontsize=9,
                color=colors[1])

plt.tight_layout()

# Save with the specified name
plt.savefig('seciit_strength_chart.png', dpi=300, bbox_inches='tight')
print(f"\nChart saved as 'seciit_strength_chart.png'")

# Show some statistics
print(f"\nStatistics:")
print(f"Total data points: {len(df_clean)}")
print(f"Average {total_strength_col}: {df_clean[total_strength_col].mean():.1f}")
print(f"Average {sanctioned_col}: {df_clean[sanctioned_col].mean():.1f}")
print(f"Maximum {total_strength_col}: {df_clean[total_strength_col].max():.1f}")
print(f"Maximum {sanctioned_col}: {df_clean[sanctioned_col].max():.1f}")
print(f"Minimum {total_strength_col}: {df_clean[total_strength_col].min():.1f}")
print(f"Minimum {sanctioned_col}: {df_clean[sanctioned_col].min():.1f}")

# Show year-wise comparison
print(f"\nYear-wise Comparison:")
for i, row in df_clean.iterrows():
    print(f"{row[year_col]}: {total_strength_col} = {row[total_strength_col]:,.0f}, {sanctioned_col} = {row[sanctioned_col]:,.0f}")
