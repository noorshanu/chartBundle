#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt

# Read the data from Sheet 4
df = pd.read_excel('assets/sheet/IITs Statistical data.xlsx', sheet_name='Sheet4')

# Clean column names (remove extra quotes if any)
df.columns = df.columns.str.strip().str.strip("'")

print("Data loaded:")
print(df.head())
print(f"\nShape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# Create the plot
plt.figure(figsize=(12, 8))
plt.plot(df['year'], df['no. of males'], marker='o', linewidth=2, markersize=6, label='No. of Males', color='blue')
plt.plot(df['year'], df['no. of females'], marker='s', linewidth=2, markersize=6, label='No. of Females', color='orange')

# Customize the plot
plt.xlabel('Year', fontsize=12, fontweight='bold')
plt.ylabel('Number of in-position Faculty', fontsize=12, fontweight='bold')
plt.title('Male vs Female in-position Faculty Trends (2013-2024)', fontsize=14, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.xticks(df['year'], rotation=45)

# Set y-axis with 500-unit intervals (0, 500, 1000, 1500, etc.)
max_males = df['no. of males'].max()
max_females = df['no. of females'].max()
y_max = max(max_males, max_females) + 1000

# Round up y_max to nearest 500 for clean ticks
y_max = ((y_max // 500) + 1) * 500

plt.ylim(bottom=0, top=y_max)
# Set y-axis ticks at intervals of 500
plt.yticks(range(0, int(y_max) + 1, 500))

# Add value labels on points
for i, row in df.iterrows():
    plt.annotate(f"{row['no. of males']:,}", 
                (row['year'], row['no. of males']), 
                textcoords="offset points", 
                xytext=(0,10), 
                ha='center', 
                fontsize=8)
    plt.annotate(f"{row['no. of females']:,}", 
                (row['year'], row['no. of females']), 
                textcoords="offset points", 
                xytext=(0,-15), 
                ha='center', 
                fontsize=8)

plt.tight_layout()

# Generate multiple charts with different names
import os
import glob

# Find existing charts and get the next number
existing_charts = glob.glob('male_female_trends_*.png')
if existing_charts:
    # Extract numbers from existing files
    numbers = []
    for chart in existing_charts:
        try:
            num = int(chart.split('_')[-1].replace('.png', ''))
            numbers.append(num)
        except:
            pass
    next_num = max(numbers) + 1 if numbers else 1
else:
    next_num = 1

chart_name = f'male_female_trends_{next_num}.png'
plt.savefig(chart_name, dpi=300, bbox_inches='tight')
print(f"\nChart saved as '{chart_name}'")

# Show some statistics
print(f"\nStatistics:")
print(f"Total males (2013-2024): {df['no. of males'].sum():,}")
print(f"Total females (2013-2024): {df['no. of females'].sum():,}")
print(f"Male to Female ratio: {df['no. of males'].sum() / df['no. of females'].sum():.2f}:1")
print(f"Peak year for males: {df.loc[df['no. of males'].idxmax(), 'year']} ({df['no. of males'].max():,})")
print(f"Peak year for females: {df.loc[df['no. of females'].idxmax(), 'year']} ({df['no. of females'].max():,})")
