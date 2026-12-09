
import pandas as pd
import os
import glob
import numpy as np

def clean_file(file_path):
    # Extension check
    ext = os.path.splitext(file_path)[1].lower()
    try:
        if ext in [".xlsx", ".xls"]: df = pd.read_excel(file_path)
        elif ext == ".tsv": df = pd.read_csv(file_path, sep='\t')
        elif ext == ".json": df = pd.read_json(file_path)
        else: df = pd.read_csv(file_path)

        # Optimization: Standardize
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
        df = df.drop_duplicates().dropna(how="all")
        
        # Fast String Cleanup
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
        
        # Save as CSV (Fastest format)
        output_name = f"cleaned_{os.path.basename(file_path).split('.')[0]}.csv"
        df.to_csv(output_name, index=False)
        return True
    except Exception as e:
        print(f"Error cleaning {file_path}: {e}")
        return False

def bulk_process(folder_path):
    # Ye folder ki saari files utha lega
    files = glob.glob(os.path.join(folder_path, "*.*"))
    print(f"Found {len(files)} files. Starting bulk cleaning...")
    
    for f in files:
        if clean_file(f):
            print(f"✅ Cleaned: {os.path.basename(f)}")

if __name__ == "__main__":
    # Apne folder ka path yahan daalo
    bulk_process("./data_folder") 
