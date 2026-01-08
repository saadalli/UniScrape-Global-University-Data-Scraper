"""
Clean the scraped data to remove navigation items and keep only actual faculty
"""
import pandas as pd

# Read the Excel file
df = pd.read_excel('Hungarian_Universities_Economics_Faculty.xlsx')

print(f"Original data: {len(df)} entries")

# Filter out non-faculty entries
exclusion_patterns = [
    'Academic Staff',
    'Academic status and ranks',
    'Administrative Personnel',
    'Faculty Management',
    'Professor Emeritus',
    'Professors of the Faculty',
    'History of the Faculty'
]

# Filter out entries that match exclusion patterns
df_clean = df[~df['Professor Name'].isin(exclusion_patterns)]

# Also filter out entries without proper emails (but keep the ones we have manually)
# Remove entries where Professor Name looks like a generic term
def is_valid_name(name):
    """Check if the name looks like a person's name"""
    if not name or pd.isna(name):
        return False

    name_lower = name.lower()

    # Exclude generic terms
    generic_terms = ['staff', 'faculty', 'personnel', 'management', 'emeritus',
                     'professors', 'history', 'status', 'ranks', 'dr.', 'prof.']

    # If the name is just a generic term
    if any(term == name_lower.strip() for term in generic_terms):
        return False

    # Must contain at least one letter
    if not any(c.isalpha() for c in name):
        return False

    # Must have reasonable length
    if len(name) < 5 or len(name) > 80:
        return False

    # Check if it's a navigation/header item
    if name in exclusion_patterns:
        return False

    return True

df_clean = df_clean[df_clean['Professor Name'].apply(is_valid_name)]

# Sort by university and name
df_clean = df_clean.sort_values(['University', 'Professor Name'])

print(f"Cleaned data: {len(df_clean)} entries")

# Save cleaned data
output_file = 'Hungarian_Universities_Economics_Faculty_CLEANED.xlsx'
df_clean.to_excel(output_file, index=False, engine='openpyxl')

print(f"\n\nBreakdown by university:")
for univ in df_clean['University'].unique():
    count = len(df_clean[df_clean['University'] == univ])
    print(f"  {univ}: {count} faculty")

print(f"\n\nCleaned data saved to: {output_file}")
print(f"\n\nAll faculty:")
print(df_clean.to_string(index=False, max_colwidth=50))
