#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the data from Sheet1 - use the first row as headers
df = pd.read_excel('assets/sheet/iitfemale.xlsx', sheet_name='Sheet1', header=0)

# Clean column names (remove extra quotes if any)
df.columns = df.columns.str.strip().str.strip("'")

print("Data loaded:")
print(df.head())
print(f"\nShape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# Handle missing data by forward filling within each institute group
# This will use the last known value for missing years
df_clean = df.copy()

# Get the correct column names
institute_col = df_clean.columns[0]  # First column is institute name
year_col = df_clean.columns[1]       # Second column is academic year
strength_col = df_clean.columns[2]   # Third column is female strength

print(f"\nUsing columns:")
print(f"Institute: {institute_col}")
print(f"Year: {year_col}")
print(f"Strength: {strength_col}")

# Convert strength column to numeric, handling any non-numeric values
df_clean[strength_col] = pd.to_numeric(df_clean[strength_col], errors='coerce')

# Forward fill missing values within each institute group
df_clean[strength_col] = df_clean.groupby(institute_col)[strength_col].ffill()

# Remove any remaining NaN values (institutes with no data at all)
df_clean = df_clean.dropna(subset=[strength_col])

print(f"\nData after cleaning:")
print(f"Shape: {df_clean.shape}")
print(f"Missing values in '{strength_col}': {df_clean[strength_col].isna().sum()}")

# Get unique institutes
institutes = df_clean[institute_col].unique()
print(f"\nNumber of unique IITs: {len(institutes)}")
print("IITs:", institutes.tolist())

# Create the line plot
plt.figure(figsize=(16, 10))

# Create a custom dark color palette avoiding yellow and light colors
custom_colors = [
    '#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd',  # Blue, Orange, Green, Red, Purple
    '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf',  # Brown, Pink, Gray, Olive, Cyan
    '#a6cee3', '#fb9a99', '#fdbf6f', '#cab2d6', '#ff9896',  # Light Blue, Light Red, Light Orange, Light Purple, Light Pink
    '#f0027f', '#386cb0', '#fdc086', '#beaed4', '#7fc97f',  # Magenta, Dark Blue, Peach, Lavender, Light Green
    '#bf5b17', '#666666', '#fb8072', '#80b1d3', '#fdb462',  # Dark Orange, Dark Gray, Salmon, Sky Blue, Light Orange
    '#b3de69', '#fccde5', '#d9d9d9', '#bc80bd', '#ccebc5',  # Light Green, Light Pink, Light Gray, Purple, Mint
    '#ffed6f', '#bebada', '#fb8072', '#80b1d3', '#fdb462',  # Yellow (will be replaced), Lavender, Salmon, Sky Blue, Light Orange
    '#b3de69', '#fccde5', '#d9d9d9', '#bc80bd', '#ccebc5'   # Light Green, Light Pink, Light Gray, Purple, Mint
]

# Replace any yellow-like colors with better alternatives
better_colors = []
for color in custom_colors:
    if 'ffed6f' in color or 'fdb462' in color or 'ff9896' in color:  # Replace yellow/light colors
        better_colors.extend(['#8B4513', '#2E8B57', '#4B0082', '#8B0000', '#006400'])  # Dark Brown, Sea Green, Indigo, Dark Red, Dark Green
    else:
        better_colors.append(color)

# Use the custom colors
colors = better_colors[:len(institutes)]

# Ensure we have enough colors for all institutes
if len(colors) < len(institutes):
    # Add more dark colors if needed
    additional_colors = [
        '#2F4F4F', '#708090', '#4682B4', '#556B2F', '#8B008B',  # Dark Slate Gray, Slate Gray, Steel Blue, Dark Olive Green, Dark Magenta
        '#B8860B', '#CD853F', '#DC143C', '#20B2AA', '#FF6347',  # Dark Goldenrod, Peru, Crimson, Light Sea Green, Tomato
        '#32CD32', '#FF4500', '#DA70D6', '#FF69B4', '#00CED1'   # Lime Green, Orange Red, Orchid, Hot Pink, Dark Turquoise
    ]
    colors.extend(additional_colors[:len(institutes) - len(colors)])

# Plot each IIT as a separate line with distinct colors
for i, institute in enumerate(institutes):
    institute_data = df_clean[df_clean[institute_col] == institute].sort_values(year_col)
    
    # Only plot if we have data
    if len(institute_data) > 0:
        plt.plot(institute_data[year_col], institute_data[strength_col], 
                 marker='o', linewidth=2.5, markersize=5, 
                 label=institute, color=colors[i], alpha=0.8)

# Customize the plot
plt.xlabel('Academic Year', fontsize=12, fontweight='bold')
plt.ylabel('In-position Female Strength', fontsize=12, fontweight='bold')
plt.title('Female Faculty Trends Across All IITs (2013-2024)', fontsize=14, fontweight='bold')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8, ncol=2)
plt.grid(True, alpha=0.3)

# Set x-axis to show years from 2013 to 2025
plt.xlim(2013, 2025)
plt.xticks(range(2013, 2026, 1), rotation=45)

# Set y-axis with 5-unit intervals (0, 5, 10, 15, etc.)
max_faculty = df_clean[strength_col].max()
y_max = ((max_faculty // 5) + 1) * 5
plt.ylim(bottom=0, top=y_max)
plt.yticks(range(0, int(y_max) + 1, 5))

plt.tight_layout()

# Save with the specified name
plt.savefig('female_iits_chart.png', dpi=300, bbox_inches='tight')
print(f"\nChart saved as 'female_iits_chart.png'")

# Show some statistics
print(f"\nStatistics:")
print(f"Total data points: {len(df_clean)}")
print(f"Average female faculty: {df_clean[strength_col].mean():.1f}")
print(f"Maximum female faculty: {df_clean[strength_col].max():.1f}")
print(f"Minimum female faculty: {df_clean[strength_col].min():.1f}")

# Show statistics for top institutes
print(f"\nTop 5 IITs by Maximum Female Faculty:")
top_institutes = df_clean.groupby(institute_col)[strength_col].max().nlargest(5)
for institute, max_faculty in top_institutes.items():
    print(f"{institute}: {max_faculty:.1f}")
