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
    # 01_data_loading.ipynb
    cells_01 = [
        {"cell_type": "markdown", "metadata": {}, "source": ["# 01 - Data Loading & Initial Inspection\n\nThis notebook demonstrates how to load the raw Global Superstore dataset using our custom `src/data_loader.py` module and inspect its initial schema and data quality."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import sys\nimport os\nsys.path.append(os.path.abspath('..'))\n\nimport pandas as pd\nfrom src.config import RAW_DATA_FILE\nfrom src.data_loader import load_csv"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 1. Load the Raw Data"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["df_raw = load_csv(RAW_DATA_FILE)\ndf_raw.head()"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 2. Inspect Schema and Data Quality"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["print(f\"Shape of dataset: {df_raw.shape}\")\nprint(\"\\nData Types:\")\nprint(df_raw.dtypes)\nprint(\"\\nMissing Values:\")\nprint(df_raw.isnull().sum())"]}
    ]
    
    # 02_data_cleaning.ipynb
    cells_02 = [
        {"cell_type": "markdown", "metadata": {}, "source": ["# 02 - Data Cleaning\n\nThis notebook processes the raw dataset by applying missing value imputation, duplicate removal, and data type casting through our `src/preprocessing.py` module. The cleaned output is saved to `data/processed/`."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import sys\nimport os\nsys.path.append(os.path.abspath('..'))\n\nfrom src.config import RAW_DATA_FILE, PROCESSED_DATA_FILE\nfrom src.data_loader import load_csv, save_csv\nfrom src.preprocessing import run_cleaning_pipeline"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 1. Load the Raw Data"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["df_raw = load_csv(RAW_DATA_FILE)\ndf_raw.head()"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 2. Execute Cleaning Pipeline"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["df_clean = run_cleaning_pipeline(df_raw)\ndf_clean.info()"]},
        {"cell_type": "markdown", "metadata": {}, "source": ["## 3. Save the Processed Data"]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["save_success = save_csv(df_clean, PROCESSED_DATA_FILE)\nprint(f\"Data successfully saved to processed folder: {save_success}\")"]}
    ]

    create_notebook(os.path.join('notebooks', '01_data_loading.ipynb'), cells_01)
    create_notebook(os.path.join('notebooks', '02_data_cleaning.ipynb'), cells_02)

if __name__ == "__main__":
    main()
