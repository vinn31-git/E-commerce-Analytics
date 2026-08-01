# E-Commerce Sales Analytics Project

## Overview
This is a production-quality Data Analysis project built to demonstrate industry-standard data analysis, software engineering, and dashboard development practices. We analyze an E-commerce sales dataset (Global Superstore), extract meaningful business insights, build reusable Python modules, and present the results in an interactive Streamlit dashboard.

## Business Problem
The goal is to understand sales patterns, identify profitable product categories, determine regional performance, and analyze the impact of discounts on overall profitability. These insights empower business stakeholders to make data-driven decisions on inventory, marketing, and logistics.

## Dataset
- **Global Superstore Dataset**: A comprehensive dataset featuring order details, shipping modes, customer segments, geography, product categories, and financial metrics (Sales, Discount, Profit, Shipping Cost).

## Features
- **Data Cleaning & Preprocessing**: Automated handling of missing values, duplicates, and data type conversions.
- **Exploratory Data Analysis (EDA)**: Comprehensive univariate, bivariate, and multivariate analysis.
- **KPI Generation**: Key metrics such as Total Sales, Total Profit, Profit Margin, and Average Order Value.
- **Interactive Dashboard**: A Streamlit application for dynamic filtering and visualization of KPIs.
- **Modular Python Code**: Business logic encapsulated into reusable scripts (`src/`) instead of scattered notebooks.

## Folder Structure
```
Ecommerce-Sales-Analytics/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── notebooks/
│   ├── 01_data_loading.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_business_analysis.ipynb
│   └── 05_optional_forecasting.ipynb
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── visualization.py
│   ├── analysis.py
│   └── utils.py
│
├── dashboard/
│   └── streamlit_app.py
│
├── reports/
│   ├── figures/
│   ├── dashboard/
│   └── report.pdf
│
├── requirements.txt
└── README.md
```

## Installation & Setup
1. Clone the repository.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Streamlit Dashboard:
   ```bash
   streamlit run dashboard/streamlit_app.py
   ```

## Future Improvements
- Integrate robust testing (pytest).
- Set up automated CI/CD pipelines.
- Implement advanced Machine Learning forecasting (ARIMA / Prophet).
