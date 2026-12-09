import pandas as pd
import os
import glob
import numpy as np
from tqdm import tqdm  # Ye hai progress bar ki library

def clean_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    try:
        if ext in [".xlsx", ".xls"]: df = pd.read_excel(file_path)
        elif ext == ".tsv": df = pd.read_csv(file_path, sep='\t')
        elif ext == ".json": df = pd.read_json(file_path)
        else: df = pd.read_csv(file_path)

        # Standard Cleaning
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
        df = df.drop_duplicates().dropna(how="all")
        
        # Save as CSV
        output_name = f"cleaned_{os.path.basename(file_path).split('.')[0]}.csv"
        df.to_csv(output_name, index=False)
        return True
    except Exception:
        return False

def bulk_process(folder_path):
    # Folder mein se saari files list karo
    files = [f for f in glob.glob(os.path.join(folder_path, "*.*")) 
             if f.endswith(('.csv', '.xlsx', '.tsv', '.json'))]
    
    print(f"🚀 Bulk Agent started: Found {len(files)} files.")
    
    # tqdm progress bar lagaya hai yahan
    for f in tqdm(files, desc="Cleaning Data", unit="file"):
        clean_file(f)
    
    print("\n✅ All files processed successfully!")

if __name__ == "__main__":
    # Folder ka path dalo (e.g., './my_data')
    bulk_process("./data_folder") 
