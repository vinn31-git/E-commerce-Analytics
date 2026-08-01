import urllib.request
import pandas as pd
import os

URL = "https://raw.githubusercontent.com/yannie28/Global-Superstore/master/Global_Superstore(CSV).csv"
RAW_DIR = os.path.join("data", "raw")
FILE_PATH = os.path.join(RAW_DIR, "superstore.csv")

def download_dataset():
    if not os.path.exists(RAW_DIR):
        os.makedirs(RAW_DIR)
    print(f"Downloading dataset from {URL}...")
    urllib.request.urlretrieve(URL, FILE_PATH)
    print(f"Dataset successfully downloaded to {FILE_PATH}")

def inspect_dataset():
    print("Loading dataset for inspection...")
    try:
        df = pd.read_csv(FILE_PATH, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(FILE_PATH, encoding='latin1')

    print("\n--- Dataset Summary ---")
    print(f"Number of rows: {df.shape[0]}")
    print(f"Number of columns: {df.shape[1]}")
    print("\nColumn names:")
    print(df.columns.tolist())
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nDuplicate rows:")
    print(df.duplicated().sum())
    print("-----------------------")

if __name__ == "__main__":
    download_dataset()
    inspect_dataset()
