import pandas as pd
import numpy as np

def calculate_kpis(df: pd.DataFrame) -> dict:
    """
    Calculates key performance indicators (KPIs) from the sales dataset.
    
    Args:
        df (pd.DataFrame): The cleaned dataset.
        
    Returns:
        dict: A dictionary containing all computed KPIs.
    """
    if df.empty:
        return {}
        
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0
    aov = total_sales / df['Order ID'].nunique() if df['Order ID'].nunique() > 0 else 0
    avg_discount = df['Discount'].mean() * 100
    
    # Calculate Orders per Customer
    orders_per_customer = df.groupby('Customer ID')['Order ID'].nunique().mean()
    
    return {
        'Total Sales': total_sales,
        'Total Profit': total_profit,
        'Profit Margin (%)': profit_margin,
        'Average Order Value (AOV)': aov,
        'Average Discount (%)': avg_discount,
        'Orders per Customer': orders_per_customer
    }

def top_performing_regions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Returns the top-performing regions by Sales and Profit.
    """
    return df.groupby('Region')[['Sales', 'Profit']].sum().sort_values(by='Sales', ascending=False)

def most_profitable_categories(df: pd.DataFrame) -> pd.DataFrame:
    """
    Returns the most profitable product categories.
    """
    return df.groupby('Category')[['Sales', 'Profit']].sum().sort_values(by='Profit', ascending=False)

def monthly_sales_trend(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates sales on a monthly basis.
    """
    # Ensure Order Date is datetime
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    trend = df.groupby(df['Order Date'].dt.to_period('M'))[['Sales', 'Profit']].sum().reset_index()
    # Convert period back to string for easier serialization/plotting
    trend['Order Date'] = trend['Order Date'].astype(str)
    return trend

def best_customers(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    """
    Returns the top customers by total sales.
    """
    return df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(top_n).reset_index()
