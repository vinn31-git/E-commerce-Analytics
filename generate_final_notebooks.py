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
    # 04_business_analysis.ipynb
    cells_04 = [
        {"cell_type": "markdown", "metadata": {}, "source": ["# 04 - Business Analysis\n\nThis notebook leverages `src/analysis.py` to calculate critical KPIs and answer core business questions."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import sys\nimport os\nsys.path.append(os.path.abspath('..'))\n\nimport pandas as pd\nfrom src.config import PROCESSED_DATA_FILE\nfrom src.data_loader import load_csv\nfrom src.analysis import calculate_kpis, top_performing_regions, most_profitable_categories, best_customers"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## Load Data"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["df = load_csv(PROCESSED_DATA_FILE)"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## Overall KPIs"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["kpis = calculate_kpis(df)\nfor k, v in kpis.items():\n    print(f\"{k}: {v:.2f}\")"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## Best Performing Region"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["print(top_performing_regions(df))"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## Most Profitable Category"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["print(most_profitable_categories(df))"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## Top Customers"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["print(best_customers(df))"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["**Recommendations:**\n1. Target marketing efforts in highly profitable regions.\n2. Re-evaluate discount strategies in low-margin categories.\n3. Implement a loyalty program for the top customers identified."]}
    ]

    # 05_optional_forecasting.ipynb (Random Forest)
    cells_05 = [
        {"cell_type": "markdown", "metadata": {}, "source": ["# 05 - Forecasting and ML\n\nIn this optional notebook, we train a simple Random Forest Regressor to predict `Profit` based on `Sales` and `Discount`."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import sys\nimport os\nsys.path.append(os.path.abspath('..'))\n\nimport pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestRegressor\nfrom sklearn.metrics import mean_squared_error, r2_score\n\nfrom src.config import PROCESSED_DATA_FILE\nfrom src.data_loader import load_csv"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["df = load_csv(PROCESSED_DATA_FILE)\n\n# Features and Target\nX = df[['Sales', 'Discount']]\ny = df['Profit']\n\n# Split\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n\n# Train Random Forest\nrf = RandomForestRegressor(n_estimators=100, random_state=42)\nrf.fit(X_train, y_train)\n\n# Predict and evaluate\npreds = rf.predict(X_test)\nprint(f\"R2 Score: {r2_score(y_test, preds):.2f}\")\nprint(f\"MSE: {mean_squared_error(y_test, preds):.2f}\")"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["**Conclusion**: The Random Forest model provides a baseline for predicting profit given sales and discount parameters."]}
    ]

    create_notebook(os.path.join('notebooks', '04_business_analysis.ipynb'), cells_04)
    create_notebook(os.path.join('notebooks', '05_optional_forecasting.ipynb'), cells_05)

if __name__ == "__main__":
    main()
