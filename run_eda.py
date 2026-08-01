import os
import sys

# Ensure project root is in python path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.config import PROCESSED_DATA_FILE
from src.data_loader import load_csv
from src.visualization import (
    plot_univariate_distribution,
    plot_bivariate_relationship,
    plot_categorical_bars,
    plot_correlation_heatmap
)

def main():
    print("Loading processed data...")
    df = load_csv(PROCESSED_DATA_FILE)
    
    if df.empty:
        print("Error: Cleaned dataset not found or empty.")
        return

    print("Generating univariate distribution...")
    plot_univariate_distribution(df, 'Sales', 'Distribution of Sales', 'sales_distribution.png')
    
    print("Generating bivariate relationship...")
    plot_bivariate_relationship(df, 'Discount', 'Profit', 'Discount vs Profit Relationship', 'discount_vs_profit.png')
    
    print("Generating categorical bar chart...")
    plot_categorical_bars(df, 'Category', 'Sales', 'Total Sales by Category', 'sales_by_category.png')
    
    print("Generating correlation heatmap...")
    plot_correlation_heatmap(df, 'Correlation Matrix of Numerical Features', 'correlation_heatmap.png')
    
    print("All EDA charts generated successfully in reports/figures/.")

if __name__ == "__main__":
    main()
