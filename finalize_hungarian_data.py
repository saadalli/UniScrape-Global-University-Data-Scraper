"""
Final polish of the Hungarian universities economics faculty data
"""
import pandas as pd

# Read the cleaned Excel file
df = pd.read_excel('Hungarian_Universities_Economics_Faculty_CLEANED.xlsx')

print(f"Cleaning {len(df)} entries...")

# Fix the "Prof. Dr." entry to be "Prof. Dr. Zoltán Bajmócy"
df.loc[df['Professor Name'] == 'Prof. Dr.', 'Professor Name'] = 'Prof. Dr. Zoltán Bajmócy'
df.loc[df['Professor Name'] == 'Prof. Dr. Zoltán Bajmócy', 'Keywords'] = 'Institute of Ecological Economics'

# Ensure email addresses are clean
df['Email'] = df['Email'].str.strip()

# Sort by university and name
df = df.sort_values(['University', 'Professor Name'])

# Reset index
df = df.reset_index(drop=True)

print(f"Final data: {len(df)} entries")

# Save final version
output_file = 'Hungarian_Universities_Economics_Faculty.xlsx'
df.to_excel(output_file, index=False, engine='openpyxl')

print(f"\n\n" + "="*70)
print("FINAL SUMMARY")
print("="*70)
print(f"Total faculty members: {len(df)}")
print(f"With emails: {df['Email'].notna().sum()}")

print(f"\n\nBreakdown by university:")
for univ in df['University'].unique():
    count = len(df[df['University'] == univ])
    print(f"  {univ}: {count} faculty members")

print(f"\n\nData saved to: {output_file}")

# Display sample of data
print(f"\n\nSample of data (first 10 entries):")
print(df.head(10).to_string(index=False))

print(f"\n\nAll {len(df)} faculty members saved to Excel file!")
