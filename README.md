# ChartBundle - IIT Faculty Analytics Dashboard

A comprehensive data visualization toolkit for analyzing Indian Institutes of Technology (IITs) faculty statistics, with a focus on gender distribution and institutional trends from 2013-2024.

## 📊 Overview

This repository contains Python scripts and data visualization tools designed to analyze and visualize faculty statistics across various IITs in India. The project focuses on:

- **Gender Distribution Analysis**: Male vs Female faculty trends over time
- **Institutional Comparisons**: Faculty strength across different IIT categories
- **Temporal Trends**: Year-wise analysis from 2013 to 2024
- **Data Visualization**: High-quality charts and graphs for presentations

## 🎯 Key Features

### 📈 Chart Generation Scripts

1. **`generate_chart.py`** - Male vs Female faculty trends (2013-2024)
   - Creates comprehensive line charts showing gender distribution
   - Includes value annotations and statistical summaries
   - Generates multiple chart versions with incremental naming

2. **`generate_IItschart.py`** - Female faculty trends across all IITs
   - Individual line charts for each IIT
   - Custom color palette for better visualization
   - Statistical analysis of top-performing institutions

3. **`generate_oldiitchart.py`** - Post-2002 established IITs analysis
   - Focuses on newer IITs established after 2002
   - Comparative analysis of faculty growth patterns

4. **`generate_seciit_chart.py`** - Faculty strength vs sanctioned positions
   - Compares actual vs sanctioned faculty positions
   - Tracks institutional capacity utilization

5. **`generate_trend_chart.py`** - Male vs Female strength share trends
   - Percentage-based analysis of gender distribution
   - Y-axis with 3-unit intervals (0-90%)

6. **`plot_male_female.py`** - Generic male/female plotting utility
   - Command-line tool for any Excel dataset
   - Automatic column detection and data processing

## 📁 Project Structure

```
chartBundle/
├── assets/
│   ├── sheet/                    # Excel data files
│   │   ├── iitfemale.xlsx
│   │   ├── IITs Statistical data.xlsx
│   │   ├── newiit.xlsx
│   │   ├── oldiit.xlsx
│   │   ├── seciit.xlsx
│   │   └── trendfemale.xlsx
│   └── *.png                     # Generated chart images
├── generate_chart.py             # Main gender trend analysis
├── generate_IItschart.py         # All IITs female faculty analysis
├── generate_oldiitchart.py       # Post-2002 IITs analysis
├── generate_seciit_chart.py      # Faculty strength analysis
├── generate_trend_chart.py       # Gender share trends
├── plot_male_female.py           # Generic plotting utility
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/chartBundle.git
   cd chartBundle
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run any chart generation script**
   ```bash
   python generate_chart.py
   ```

## 📊 Usage Examples

### Generate Male vs Female Trends
```bash
python generate_chart.py
```
This will create a chart showing male vs female faculty trends from 2013-2024.

### Analyze Female Faculty Across All IITs
```bash
python generate_IItschart.py
```
Generates a comprehensive chart showing female faculty trends for each IIT.

### Use Generic Plotting Tool
```bash
python plot_male_female.py --input assets/sheet/your_data.xlsx --output chart.png
```

## 📋 Dependencies

- **pandas** (≥2.0.0) - Data manipulation and analysis
- **matplotlib** (≥3.0.0) - Data visualization and plotting
- **numpy** (≥1.20.0) - Numerical computing
- **openpyxl** (≥3.0.0) - Excel file reading/writing

## 📈 Data Sources

The project uses Excel files containing IIT faculty statistics:
- Faculty strength data (2013-2024)
- Gender distribution statistics
- Institutional capacity data
- Sanctioned vs actual positions

## 🎨 Chart Features

- **High Resolution**: All charts generated at 300 DPI
- **Professional Styling**: Clean, publication-ready visualizations
- **Custom Color Palettes**: Optimized for clarity and accessibility
- **Statistical Annotations**: Value labels and summary statistics
- **Responsive Design**: Optimized for various display sizes

## 🔧 Customization

### Modifying Chart Styles
Each script includes customizable parameters:
- Figure sizes and DPI settings
- Color schemes and marker styles
- Font sizes and weights
- Grid and legend positioning

### Adding New Data Sources
1. Place new Excel files in `assets/sheet/`
2. Modify the file path in the respective script
3. Adjust column names if needed
4. Run the script to generate new charts

## 📊 Output Examples

The scripts generate various types of visualizations:
- **Line Charts**: Temporal trends and comparisons
- **Multi-line Charts**: Institutional comparisons
- **Annotated Charts**: Value labels for better readability
- **Statistical Summaries**: Console output with key metrics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Data sources: IIT statistical databases
- Visualization inspiration: Academic research standards
- Python community: Open-source libraries and tools

## 📞 Support

For questions, issues, or contributions:
- Open an issue on GitHub
- Contact the maintainer
- Check the documentation in each script

---

**Note**: This project is designed for educational and research purposes. Please ensure you have proper permissions for any data used in your analysis.
