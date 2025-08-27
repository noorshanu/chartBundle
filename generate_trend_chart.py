import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def generate_trend_chart():
    """
    Generate a line chart from trendfemale.xlsx file - Sheet 5
    X-axis: Years (2013-2024)
    Y-axis: Male and Female strength values with 3-6-9-12 intervals up to 90-100
    """
    
    # Read the Excel file - Sheet 5
    try:
        df = pd.read_excel('assets/sheet/trendfemale.xlsx', sheet_name=4)  # Sheet 5 (0-indexed)
        print("Excel file loaded successfully from Sheet 5!")
        print("Columns found:", df.columns.tolist())
        print("First few rows:")
        print(df.head(10))
    except Exception as e:
        print(f"Error reading Excel file Sheet 5: {e}")
        return
    
    # Clean the data - remove rows with NaN values
    df_clean = df.dropna()
    
    print("\nData types after cleaning:")
    print(df_clean.dtypes)
    print("\nSample of cleaned data:")
    print(df_clean.head(10))
    
    # Create the chart with only two lines - Male and Female strength
    plt.figure(figsize=(12, 8))
    
    # Plot Male strength (mashare) and Female strength (femshare)
    plt.plot(df_clean['year'], df_clean['mashare'], 
             marker='o', linewidth=3, markersize=8, 
             color='#1f77b4', label='Male Strength')
    
    plt.plot(df_clean['year'], df_clean['femshare'], 
             marker='s', linewidth=3, markersize=8, 
             color='#d62728', label='Female Strength')
    
    # Customize the chart
    plt.title('Male vs Female Strength Trends Over Years (Sheet 5)', 
              fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Year', fontsize=14, fontweight='bold')
    plt.ylabel('Strength Share (%)', fontsize=14, fontweight='bold')
    
    # Set X-axis ticks for years 2013-2024
    plt.xticks(range(2013, 2025), rotation=45)
    
    # Set Y-axis ticks with intervals of 3 (3, 6, 9, 12, etc.) up to 90
    y_ticks = list(range(0, 91, 3))  # 0, 3, 6, 9, 12, ..., 90
    plt.yticks(y_ticks)
    
    # Customize grid
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Customize legend - move to center
    plt.legend(fontsize=12, loc='center', bbox_to_anchor=(0.5, 0.5))
    
    # Set Y-axis limits
    plt.ylim(0, 90)
    
    # Adjust layout
    plt.tight_layout()
    
    # Save the chart
    output_path = 'assets/trend_chart.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\nChart saved as: {output_path}")
    
    # Show the chart
    plt.show()
    
    # Print summary statistics
    print("\nSummary Statistics:")
    print(f"Male Strength - Min: {df_clean['mashare'].min():.2f}, Max: {df_clean['mashare'].max():.2f}, Mean: {df_clean['mashare'].mean():.2f}")
    print(f"Female Strength - Min: {df_clean['femshare'].min():.2f}, Max: {df_clean['femshare'].max():.2f}, Mean: {df_clean['femshare'].mean():.2f}")
    print(f"Y-axis range: 0 to 90 with intervals of 3")

if __name__ == "__main__":
    generate_trend_chart()
