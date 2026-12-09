
import pandas as pd
import os
import time
import numpy as np

def professional_cleaner(input_file):
    start_time = time.time()
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    # Load file based on extension
    ext = os.path.splitext(input_file)[1].lower()
    if ext in [".xlsx", ".xls"]:
        df = pd.read_excel(input_file)
    elif ext == ".tsv":
        df = pd.read_csv(input_file, sep='\t')
    elif ext == ".json":
        df = pd.read_json(input_file)
    else:
        df = pd.read_csv(input_file)

    initial_rows = len(df)
    print(f"Cleaning: {input_file} | Rows: {initial_rows}")

    # Standardize Headers
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Clean object columns
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace(['nan', 'None', ''], np.nan)

    df = df.dropna(how="all")

    # Smart Formatting
    if "full_name" in df.columns:
        df["full_name"] = df["full_name"].str.title()
    if "email" in df.columns:
        df["email"] = df["email"].str.lower()
    if "phone" in df.columns:
        df["phone"] = df["phone"].astype(str).apply(lambda x: ''.join(filter(str.isdigit, x)))

    df = df.drop_duplicates()

    # Save output
    output_file = f"cleaned_data_results{ext}"
    if ext == ".xlsx": df.to_excel(output_file, index=False)
    elif ext == ".json": df.to_json(output_file, orient="records", indent=2)
    else: df.to_csv(output_file, index=False)

    print(f"Done! Saved as {output_file} in {round(time.time() - start_time, 2)}s")

if __name__ == "__main__":
    # Just point to the file name
    professional_cleaner("data.csv")
