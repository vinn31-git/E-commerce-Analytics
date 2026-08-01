import pandas as pd
from typing import Optional
from pathlib import Path
from src.utils import setup_logger

# Initialize logger for this module
logger = setup_logger(__name__)

def load_csv(file_path: Path | str, encoding: str = 'utf-8') -> pd.DataFrame:
    """
    Loads a CSV file into a Pandas DataFrame.
    Includes fallback encoding support if UTF-8 fails (common with Superstore data).
    
    Args:
        file_path (Path | str): The path to the CSV file to load.
        encoding (str): Default encoding to attempt first. Default is 'utf-8'.
        
    Returns:
        pd.DataFrame: The loaded DataFrame, or an empty DataFrame if loading fails.
    """
    path_obj = Path(file_path)
    
    if not path_obj.exists():
        logger.error(f"File not found: {path_obj}")
        raise FileNotFoundError(f"File not found: {path_obj}")
        
    try:
        logger.info(f"Attempting to load {path_obj} with encoding '{encoding}'...")
        df = pd.read_csv(path_obj, encoding=encoding)
        logger.info(f"Successfully loaded data with shape: {df.shape}")
        return df
        
    except UnicodeDecodeError:
        logger.warning(f"Encoding '{encoding}' failed. Falling back to 'latin1'.")
        try:
            # Fallback encoding often needed for legacy datasets
            df = pd.read_csv(path_obj, encoding='latin1')
            logger.info(f"Successfully loaded data with fallback encoding 'latin1'. Shape: {df.shape}")
            return df
        except Exception as e:
            logger.error(f"Failed to load data with fallback encoding: {e}")
            raise
            
    except Exception as e:
        logger.error(f"Unexpected error loading {path_obj}: {e}")
        raise

def save_csv(df: pd.DataFrame, file_path: Path | str) -> bool:
    """
    Saves a Pandas DataFrame to a CSV file.
    
    Args:
        df (pd.DataFrame): The DataFrame to save.
        file_path (Path | str): Destination path for the CSV file.
        
    Returns:
        bool: True if save was successful, False otherwise.
    """
    try:
        path_obj = Path(file_path)
        logger.info(f"Saving DataFrame to {path_obj}...")
        
        # We use index=False to avoid writing the pandas index column to the file
        df.to_csv(path_obj, index=False)
        
        logger.info("Successfully saved DataFrame.")
        return True
    except Exception as e:
        logger.error(f"Failed to save DataFrame to {file_path}: {e}")
        return False
