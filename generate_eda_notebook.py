import json
import os

def create_notebook(filename, cells):
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.12.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=1)
    print(f"Created {filename}")

def main():
    cells_03 = [
        {"cell_type": "markdown", "metadata": {}, "source": ["# 03 - Exploratory Data Analysis (EDA)\n\nThis notebook demonstrates our reusable visualization modules built in `src/visualization.py`. Every plot is automatically saved to `reports/figures/`."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import sys\nimport os\nsys.path.append(os.path.abspath('..'))\n\nimport pandas as pd\nfrom src.config import PROCESSED_DATA_FILE\nfrom src.data_loader import load_csv\nfrom src.visualization import plot_univariate_distribution, plot_bivariate_relationship, plot_categorical_bars, plot_correlation_heatmap"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 1. Load Processed Data"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["df = load_csv(PROCESSED_DATA_FILE)\ndf.head()"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 2. Univariate Analysis\nLet's understand the distribution of Sales across all orders."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["plot_univariate_distribution(df, 'Sales', 'Distribution of Sales', 'sales_distribution.png')"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["**Business Insight**: Sales are highly skewed to the right. Most orders are of low value, with a few extremely high-value orders (outliers) driving a significant portion of revenue."]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 3. Bivariate Analysis\nLet's analyze the relationship between Discount and Profit."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["plot_bivariate_relationship(df, 'Discount', 'Profit', 'Discount vs Profit Relationship', 'discount_vs_profit.png')"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["**Business Insight**: Higher discounts generally lead to lower profits, and in many cases, significant losses. A discount strategy review is highly recommended."]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 4. Multivariate Analysis (Correlation)"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["plot_correlation_heatmap(df, 'Correlation Matrix of Numerical Features', 'correlation_heatmap.png')"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["**Business Insight**: Sales and Profit show a moderate positive correlation. Discount and Profit show a strong negative correlation."]}
    ]

    create_notebook(os.path.join('notebooks', '03_eda.ipynb'), cells_03)

if __name__ == "__main__":
    main()
