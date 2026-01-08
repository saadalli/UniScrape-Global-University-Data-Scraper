"""
Clean the Corvinus and BME data to remove non-faculty entries
"""
import pandas as pd

# Read the Excel file
df = pd.read_excel('Corvinus_BME_Economics_Faculty.xlsx')

print(f"Original data: {len(df)} entries")

# Filter out non-faculty entries
exclusion_patterns = [
    'Academic Contacts',
    'Contact',
    'Contact us',
    'Contacts'
]

# Filter out entries that match exclusion patterns
df_clean = df[~df['Professor Name'].isin(exclusion_patterns)]

# Also filter where Professor Name looks generic
def is_valid_name(name):
    """Check if the name looks like a person's name"""
    if not name or pd.isna(name):
        return False

    name_lower = name.lower()

    # Exclude generic terms
    if name_lower in ['contact', 'contacts', 'academic contacts', 'contact us']:
        return False

    # Must contain at least one letter
    if not any(c.isalpha() for c in name):
        return False

    # Must have reasonable length
    if len(name) < 3 or len(name) > 80:
        return False

    return True

df_clean = df_clean[df_clean['Professor Name'].apply(is_valid_name)]

# Sort by university and name
df_clean = df_clean.sort_values(['University', 'Professor Name'])

# Reset index
df_clean = df_clean.reset_index(drop=True)

print(f"Cleaned data: {len(df_clean)} entries")

# Save cleaned data
output_file = 'Corvinus_BME_Economics_Faculty.xlsx'
df_clean.to_excel(output_file, index=False, engine='openpyxl')

print(f"\n\n" + "="*70)
print("FINAL SUMMARY")
print("="*70)
print(f"Total faculty members: {len(df_clean)}")
print(f"With emails: {df_clean['Email'].notna().sum()}")

print(f"\n\nBreakdown by university:")
for univ in df_clean['University'].unique():
    count = len(df_clean[df_clean['University'] == univ])
    print(f"  {univ}: {count} faculty members")

print(f"\n\nData saved to: {output_file}")

# Display all data
print(f"\n\nAll {len(df_clean)} faculty members:")
print(df_clean.to_string(index=False, max_colwidth=45))
