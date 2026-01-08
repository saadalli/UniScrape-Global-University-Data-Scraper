#!/usr/bin/env python3
"""
Consolidate all Excel results into one master file
"""

import pandas as pd
import os
from glob import glob

# Get all Excel files in current directory (excluding temp files)
excel_files = [f for f in glob("*.xlsx") if not f.startswith("~$") and "MASTER" not in f and "complete" not in f]

print(f"\n{'='*70}")
print(f"📊 CONSOLIDATING ALL RESULTS")
print(f"{'='*70}")
print(f"Found {len(excel_files)} Excel files:")
for f in excel_files:
    print(f"  - {f}")

all_data = []

for file in excel_files:
    try:
        df = pd.read_excel(file)
        print(f"\n✅ {file}: {len(df)} rows")

        # Display sample data
        if len(df) > 0:
            print(f"   Columns: {', '.join(df.columns.tolist())}")
            print(f"   Emails: {df['Email'].notna().sum() if 'Email' in df.columns else 0}")

        all_data.append(df)
    except Exception as e:
        print(f"❌ Error reading {file}: {e}")

if all_data:
    # Concatenate all dataframes
    master_df = pd.concat(all_data, ignore_index=True)

    # Remove duplicates based on name
    initial_count = len(master_df)
    if 'Professor Name' in master_df.columns:
        master_df = master_df.drop_duplicates(subset=['Professor Name'], keep='first')
    elif 'Name' in master_df.columns:
        master_df = master_df.drop_duplicates(subset=['Name'], keep='first')

    print(f"\n{'='*70}")
    print(f"📈 CONSOLIDATION SUMMARY")
    print(f"{'='*70}")
    print(f"Total rows before deduplication: {initial_count}")
    print(f"Total rows after deduplication: {len(master_df)}")
    print(f"Duplicates removed: {initial_count - len(master_df)}")

    # Count emails
    email_col = 'Email' if 'Email' in master_df.columns else 'email'
    if email_col in master_df.columns:
        emails_count = master_df[email_col].notna().sum()
        emails_filled = master_df[master_df[email_col].str.len() > 0] if email_col in master_df.columns else master_df[master_df[email_col].notna()]
        emails_count = len(emails_filled)
        print(f"Total with emails: {emails_count} ({emails_count/len(master_df)*100:.1f}%)")

    # Save to master file
    master_file = "MASTER_ALL_UNIVERSITIES.xlsx"
    master_df.to_excel(master_file, index=False, engine='openpyxl')

    print(f"\n💾 Saved master file: {master_file}")
    print(f"{'='*70}")

    # Also save as CSV for easy viewing
    csv_file = "MASTER_ALL_UNIVERSITIES.csv"
    master_df.to_csv(csv_file, index=False)
    print(f"💾 Also saved as: {csv_file}")
    print(f"{'='*70}\n")
else:
    print("❌ No data to consolidate")
