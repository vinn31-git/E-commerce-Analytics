<div align="center">
  
# 🛒 Global E-Commerce Sales & Profitability Analytics

[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Live App](https://img.shields.io/badge/Live_App-Streamlit-success.svg)](https://e-commerce-analytics-vn3vfnuaattngqwp7rjmnk.streamlit.app/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An end-to-end, production-ready Business Intelligence platform analyzing global retail data. Features a modular Python backend, automated data pipelines, machine learning forecasting, and a real-time interactive dashboard.

[Live Demo](https://e-commerce-analytics-vn3vfnuaattngqwp7rjmnk.streamlit.app/) • [Installation](#-quick-start) • [Project Architecture](#-project-architecture) • [Business Insights](#-key-business-insights)

</div>

---

## 📖 Overview

This project was built to demonstrate industry-standard data analysis and software engineering practices. Unlike standard data science portfolios consisting of a single messy Jupyter Notebook, this repository is architected like a **real-world production application**. 

All core business logic, data cleaning, and KPI generation are abstracted into reusable, fully-documented Python modules (`src/`), while notebooks are kept strictly for exploration and model training.

### 🎯 Core Objectives
*   **Identify Margin Leakages**: Analyze the relationship between product discounts and overall profitability.
*   **Regional Performance**: Pinpoint high-performing and low-performing geographical markets.
*   **Predictive Forecasting**: Utilize Machine Learning (Random Forest) to forecast expected profit based on sales volume and discount thresholds.
*   **Stakeholder Reporting**: Deliver an interactive Streamlit dashboard for non-technical stakeholders to slice and filter data in real-time.

---

## 🚀 Interactive Dashboard

The project includes a fully interactive Streamlit dashboard. 

🌟 **[Click here to view the live Interactive Dashboard!](https://e-commerce-analytics-vn3vfnuaattngqwp7rjmnk.streamlit.app/)**

### Features:
- **Dynamic KPI Cards:** Total Sales, Profit, Profit Margin, and Average Order Value dynamically update based on filters.
- **Advanced Filtering:** Slice data by Region, Category, Segment, and State.
- **Interactive Visualizations:** Built with Plotly for hover-tooltips, zooming, and dynamic scaling.

<details>
<summary><b>📸 Click to see Dashboard Preview (Placeholder)</b></summary>
<br>
<i>*(Note: When you push to GitHub, replace this line with a screenshot of your running Streamlit app!)*</i>
<br>
<img src="https://via.placeholder.com/800x400.png?text=Dashboard+Screenshot+Here" alt="Dashboard Preview">
</details>

---

## 🏗️ Project Architecture

```text
Ecommerce-Sales-Analytics/
│
├── data/                      # Data storage (git-ignored)
│   ├── raw/                   # Original, immutable datasets
│   └── processed/             # Cleaned datasets ready for modeling
│
├── notebooks/                 # Exploratory Jupyter Notebooks
│   ├── 01_data_loading.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_business_analysis.ipynb
│   └── 05_optional_forecasting.ipynb
│
├── src/                       # 🧠 Core Business Logic (Modular Python)
│   ├── __init__.py
│   ├── config.py              # Centralized configuration and path management
│   ├── data_loader.py         # Robust ingestion scripts with encoding fallbacks
│   ├── preprocessing.py       # Automated cleaning and type-casting pipelines
│   ├── visualization.py       # Reusable matplotlib/seaborn plotting functions
│   ├── analysis.py            # KPI mathematical definitions and aggregations
│   └── utils.py               # Shared utilities (e.g., standardized logging)
│
├── dashboard/                 
│   └── streamlit_app.py       # The interactive frontend application
│
├── reports/                   
│   ├── figures/               # Auto-generated high-res analytical charts
│   └── report.pdf             # Executive business summary report
│
├── requirements.txt           # Dependency management
└── README.md                  
```

---

## ⚡ Quick Start

Follow these steps to run the pipeline and dashboard on your local machine.

### 1. Clone the repository
```bash
git clone https://github.com/vinn31-git/E-commerce-Analytics
cd ecommerce-sales-analytics
```

### 2. Set up a virtual environment
```bash
# Windows
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Dashboard
```bash
streamlit run dashboard/streamlit_app.py
```
The dashboard will automatically open in your default web browser at `http://localhost:8501`.

---

## 📈 Key Business Insights

Based on our automated EDA and Business Analysis pipeline, several critical insights were identified:

1. **The Discount Trap**: There is a strong negative correlation between the discount offered and resulting profit. Discounts exceeding 20% frequently result in negative margins (net losses) and should be heavily restricted.
2. **Pareto Principle in Action**: Sales distribution is highly right-skewed. A small fraction of enterprise/corporate orders drive the vast majority of top-line revenue.
3. **Regional Disparities**: Certain geographic regions consistently outperform others. Marketing budgets should be reallocated from the bottom 10% of states into the top 3 highest-converting regions.

*(For a full breakdown, view the generated `reports/report.pdf`)*

---

## 🛠️ Built With

*   **Data Processing:** `Pandas`, `NumPy`
*   **Machine Learning:** `Scikit-Learn` (Random Forest)
*   **Visualization:** `Plotly`, `Seaborn`, `Matplotlib`
*   **Frontend / Dashboard:** `Streamlit`
*   **Reporting:** `fpdf2`, `Jupyter`

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/vinn31-git/ecommerce-sales-analytics/issues).

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 👤 About the Author

I am a passionate Data Analyst and Software Engineer focused on building robust, scalable analytics pipelines and data products. I specialize in turning raw, chaotic data into actionable business intelligence using Python, Machine Learning, and modern dashboarding frameworks.

## 📬 Contact & Links

- **LinkedIn:** [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)
- **GitHub:** [vinn31-git](https://github.com/vinn31-git)
- **Portfolio:** [Your Portfolio Website](https://yourwebsite.com)
- **Email:** [your.email@example.com](mailto:your.email@example.com)

---

<div align="center">
  <p>Crafted with ❤️ by a Data-Driven Engineer</p>
</div>
