import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path
from src.config import FIGURES_DIR
from src.utils import setup_logger

logger = setup_logger(__name__)

# Set a professional style for all plots
sns.set_theme(style="whitegrid", palette="muted")

def _save_figure(fig, filename: str):
    """
    Internal helper to save a figure to the designated figures directory.
    """
    path = FIGURES_DIR / filename
    try:
        fig.savefig(path, bbox_inches='tight', dpi=300)
        logger.info(f"Figure saved to {path}")
    except Exception as e:
        logger.error(f"Failed to save figure {filename}: {e}")

def plot_univariate_distribution(df: pd.DataFrame, column: str, title: str, filename: str):
    """
    Plots the distribution of a single numerical variable.
    
    Args:
        df (pd.DataFrame): The dataset.
        column (str): The name of the numerical column to plot.
        title (str): Title of the plot.
        filename (str): Name of the file to save the plot as.
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(df[column], kde=True, bins=30, ax=ax)
    
    ax.set_title(title, fontsize=14, pad=15)
    ax.set_xlabel(column, fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    
    _save_figure(fig, filename)
    plt.close(fig)

def plot_bivariate_relationship(df: pd.DataFrame, x_col: str, y_col: str, title: str, filename: str):
    """
    Plots the relationship between two numerical variables using a scatter plot.
    
    Args:
        df (pd.DataFrame): The dataset.
        x_col (str): Variable for X-axis.
        y_col (str): Variable for Y-axis.
        title (str): Title of the plot.
        filename (str): Name of the file to save the plot as.
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=df, x=x_col, y=y_col, alpha=0.6, ax=ax)
    
    ax.set_title(title, fontsize=14, pad=15)
    ax.set_xlabel(x_col, fontsize=12)
    ax.set_ylabel(y_col, fontsize=12)
    
    _save_figure(fig, filename)
    plt.close(fig)

def plot_categorical_bars(df: pd.DataFrame, category_col: str, value_col: str, title: str, filename: str, top_n: int = 10):
    """
    Plots a horizontal bar chart for categorical data aggregated by a value column.
    
    Args:
        df (pd.DataFrame): The dataset.
        category_col (str): The categorical variable.
        value_col (str): The numerical variable to aggregate (sum).
        title (str): Title of the plot.
        filename (str): Name of the file to save the plot as.
        top_n (int): Number of top categories to display.
    """
    # Aggregate data
    agg_df = df.groupby(category_col)[value_col].sum().reset_index()
    agg_df = agg_df.sort_values(by=value_col, ascending=False).head(top_n)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=agg_df, x=value_col, y=category_col, ax=ax, hue=category_col, palette="viridis", legend=False)
    
    ax.set_title(title, fontsize=14, pad=15)
    ax.set_xlabel(value_col, fontsize=12)
    ax.set_ylabel(category_col, fontsize=12)
    
    _save_figure(fig, filename)
    plt.close(fig)

def plot_correlation_heatmap(df: pd.DataFrame, title: str, filename: str):
    """
    Plots a correlation heatmap for all numerical columns in the dataset.
    
    Args:
        df (pd.DataFrame): The dataset.
        title (str): Title of the plot.
        filename (str): Name of the file to save the plot as.
    """
    numerical_df = df.select_dtypes(include=['number'])
    
    fig, ax = plt.subplots(figsize=(12, 8))
    corr = numerical_df.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", ax=ax, linewidths=0.5)
    
    ax.set_title(title, fontsize=14, pad=15)
    
    _save_figure(fig, filename)
    plt.close(fig)
