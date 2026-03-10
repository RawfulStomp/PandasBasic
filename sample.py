import pandas as pd
import os

# Path to your Downloads folder
downloads_folder = os.path.expanduser("~/Downloads")

# Specify the CSV file name
csv_file = "ifood_df.csv"  # Change this to your actual CSV filename
csv_path = os.path.join(downloads_folder, csv_file)

# Read the CSV file
try:
    df = pd.read_csv(csv_path)
    
    # Display the first few rows
    print("First few rows of the data:")
    print(df.head())
    
    # Display basic info about the data
    print("\nData shape (rows, columns):", df.shape)
    print("\nColumn names:")
    print(df.columns.tolist())
    
    # Display data types
    print("\nData types:")
    print(df.dtypes)
    
    # Display all columns (if needed)
    # pd.set_option('display.max_columns', None)
    
    # Display basic statistics
    print("\nBasic statistics:")
    print(df.describe())
    
except FileNotFoundError:
    print(f"Error: Could not find the file at {csv_path}")
    print(f"Please make sure your CSV file is in: {downloads_folder}")
except Exception as e:
    print(f"Error reading the CSV file: {e}")
