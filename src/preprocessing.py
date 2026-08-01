import pandas as pd
import numpy as np
from src.utils import setup_logger

logger = setup_logger(__name__)

def clean_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handles missing values in the DataFrame.
    Specifically for the Superstore dataset, we typically see missing 'Postal Code' values.
    
    Args:
        df (pd.DataFrame): The raw DataFrame.
        
    Returns:
        pd.DataFrame: DataFrame with handled missing values.
    """
    logger.info("Checking for missing values...")
    df_clean = df.copy()
    
    # Calculate missing values before cleaning
    missing_counts = df_clean.isnull().sum()
    if missing_counts.sum() > 0:
        logger.info(f"Found missing values:\n{missing_counts[missing_counts > 0]}")
    
    # Example approach: fill missing Postal Codes with a placeholder (e.g., 0)
    # Alternatively, you could drop the column if it's not heavily used, but we keep it
    if 'Postal Code' in df_clean.columns:
        df_clean['Postal Code'] = df_clean['Postal Code'].fillna(0)
        logger.info("Filled missing 'Postal Code' values with 0.")
        
    # Drop any remaining rows with critical missing values (e.g., missing Sales/Profit)
    df_clean = df_clean.dropna(subset=['Sales', 'Profit'])
    
    return df_clean

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identifies and removes duplicate records.
    
    Args:
        df (pd.DataFrame): The DataFrame to process.
        
    Returns:
        pd.DataFrame: DataFrame with duplicates removed.
    """
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        logger.info(f"Found {duplicates} duplicate rows. Removing them...")
        df = df.drop_duplicates()
        logger.info("Duplicates removed successfully.")
    else:
        logger.info("No duplicate rows found.")
        
    return df

def convert_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converts columns to their appropriate data types.
    Ensures dates are datetime objects and categorical fields are strings.
    
    Args:
        df (pd.DataFrame): The DataFrame to cast types on.
        
    Returns:
        pd.DataFrame: DataFrame with corrected data types.
    """
    logger.info("Converting data types (e.g., datetime casting)...")
    df_converted = df.copy()
    
    date_columns = ['Order Date', 'Ship Date']
    for col in date_columns:
        if col in df_converted.columns:
            # We use dayfirst=False as standard Superstore dates are typically MM/DD/YYYY
            # errors='coerce' turns unparseable dates to NaT (Not a Time)
            df_converted[col] = pd.to_datetime(df_converted[col], errors='coerce')
            logger.info(f"Converted '{col}' to datetime format.")
            
    # Ensure ID columns are treated as strings (categorical) rather than numerical
    if 'Postal Code' in df_converted.columns:
        df_converted['Postal Code'] = df_converted['Postal Code'].astype(int).astype(str)
        # Revert the '0' placeholder back to 'Unknown' for better reporting
        df_converted['Postal Code'] = df_converted['Postal Code'].replace('0', 'Unknown')
        
    return df_converted

def run_cleaning_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """
    Executes the entire cleaning pipeline sequentially.
    
    Args:
        df (pd.DataFrame): Raw DataFrame.
        
    Returns:
        pd.DataFrame: Fully cleaned DataFrame ready for EDA.
    """
    logger.info("--- Starting Data Cleaning Pipeline ---")
    
    df = clean_missing_values(df)
    df = remove_duplicates(df)
    df = convert_data_types(df)
    
    logger.info("--- Data Cleaning Pipeline Completed ---")
    return df
