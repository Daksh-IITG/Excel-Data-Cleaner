
cd ~/Desktop/Excel-Data-Cleaner-main && cat << 'EOF' > cleaner.py
import pandas as pd
import os
import time

def professional_cleaner(input_file):
    start_time = time.time()

    if not os.path.exists(input_file):
        print(f"❌ Error: {input_file} not found.")
        return

    # 1. Loading Data (Supports Excel & CSV)
    if input_file.lower().endswith(('.xlsx', '.xls')):
        df = pd.read_excel(input_file)
    else:
        df = pd.read_csv(input_file)
    initial_rows = len(df)

    print(f"🚀 Initializing Cleaning Agent for: {input_file}")
    print(f"📊 Total rows loaded: {initial_rows}")

    # 2. Standardize Headers
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # 3. Clean & Standardize All Text Columns First
    for col in df.select_dtypes(include=['object', 'string']).columns:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace({'': pd.NA, 'nan': pd.NA, 'None': pd.NA})

    # 4. Remove Empty Rows
    df = df.dropna(how='all')

    # 5. Standardize Names, Emails, Phones, and Status BEFORE Deduplicating
    if 'full_name' in df.columns:
        df['full_name'] = df['full_name'].str.title()
    if 'email' in df.columns:
        df['email'] = df['email'].str.lower()
    if 'phone' in df.columns:
        df['phone'] = df['phone'].astype(str).apply(lambda x: ''.join(filter(str.isdigit, x)))
    if 'status' in df.columns:
        df['status'] = df['status'].str.title()

    # 6. Now Handle Duplicates (After everything is standardized!)
    df = df.drop_duplicates()

    # 7. Save Cleaned Data (Matches Input Format)
    if input_file.lower().endswith(('.xlsx', '.xls')):
        output_file = "cleaned_data_results.xlsx"
        df.to_excel(output_file, index=False)
    else:
        output_file = "cleaned_data_results.csv"
        df.to_csv(output_file, index=False)

    # 8. Generate Professional Report
    end_time = time.time()
    print("\n" + "="*30)
    print("✅ CLEANING COMPLETE")
    print("="*30)
    print(f"Rows Removed:     {initial_rows - len(df)}")
    print(f"Final Row Count:  {len(df)}")
    print(f"Time Taken:       {round(end_time - start_time, 4)} seconds")
    print(f"Output saved to:  {output_file}")
    print("="*30)

if __name__ == "__main__":
    professional_cleaner("data.csv")
EOF
