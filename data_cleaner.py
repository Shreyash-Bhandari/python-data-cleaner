# data_cleaner.py
# Simple CSV Data Cleaner & Summary (Beginner-friendly)
# Usage: python data_cleaner.py input.csv cleaned_output.csv

import sys
import pandas as pd

def read_csv(path):
    return pd.read_csv(path)

def clean_dataframe(df):
    # Strip whitespace from string columns
    str_cols = df.select_dtypes(include=["object"]).columns
    for col in str_cols:
        df[col] = df[col].astype(str).str.strip()

    # Fill obvious missing values: numeric -> NaN stays, string -> 'NA'
    for col in df.select_dtypes(include=["object"]).columns:
        df[col].replace({"": None, "nan": None}, inplace=True)
        df[col].fillna("NA", inplace=True)

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    return df

def summary_report(df):
    report = {}
    report['rows'] = df.shape[0]
    report['columns'] = df.shape[1]
    report['missing_per_column'] = df.isna().sum().to_dict()
    # Numeric summary (if any numeric columns)
    report['numeric_summary'] = df.select_dtypes(include=['number']).describe().to_dict()
    return report

def print_report(report):
    print("=== Data Summary ===")
    print(f"Rows: {report['rows']}, Columns: {report['columns']}")
    print("\nMissing values per column:")
    for k, v in report['missing_per_column'].items():
        print(f"  {k}: {v}")
    if report['numeric_summary']:
        print("\nNumeric columns summary (count, mean, std, min, 25%, 50%, 75%, max):")
        for col, stats in report['numeric_summary'].items():
            print(f"  {col}: mean={stats.get('mean', 'NA')}, count={stats.get('count', 'NA')}")

def main():
    if len(sys.argv) < 3:
        print("Usage: python data_cleaner.py input.csv cleaned_output.csv")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    try:
        df = read_csv(input_file)
    except Exception as e:
        print(f"Error reading {input_file}: {e}")
        sys.exit(1)

    df_clean = clean_dataframe(df)
    report = summary_report(df_clean)
    print_report(report)

    try:
        df_clean.to_csv(output_file, index=False)
        print(f"\nCleaned data saved to: {output_file}")
    except Exception as e:
        print(f"Error writing {output_file}: {e}")

if __name__ == "__main__":
    main()
