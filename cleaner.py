import pandas as pd
import os
import time

def professional_cleaner(input_file):
    start_time = time.time()
    
    if not os.path.exists(input_file):
        print(f"❌ Error: {input_file} not found.")
        return

    # 1. Loading Data
    df = pd.read_csv(input_file)
    initial_rows = len(df)
    
    print(f"🚀 Initializing Cleaning Agent for: {input_file}")
    print(f"📊 Total rows loaded: {initial_rows}")

    # 2. Standardize Headers
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # 3. Handle Duplicates (Standardize first to catch tricky ones)
    df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
    df['email'] = df['email'].str.lower()
    df = df.drop_duplicates()

    # 4. Remove empty rows
    df = df.dropna(how='all')

    # 5. Clean Phone Numbers (Digits only)
    if 'phone' in df.columns:
        df['phone'] = df['phone'].astype(str).apply(lambda x: ''.join(filter(str.isdigit, x)))

    # 6. Save Cleaned Data
    output_file = "cleaned_data_results.csv"
    df.to_csv(output_file, index=False)
    
    # 7. Generate Professional Report
    end_time = time.time()
    print("\n" + "="*30)
    print("✅ CLEANING COMPLETE")
    print("="*30)
    print(f"Rows Removed:    {initial_rows - len(df)}")
    print(f"Final Row Count: {len(df)}")
    print(f"Time Taken:      {round(end_time - start_time, 4)} seconds")
    print(f"Output saved to: {output_file}")
    print("="*30)

if __name__ == "__main__":
    professional_cleaner("data.csv")
