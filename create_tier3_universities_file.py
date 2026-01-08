import pandas as pd
from openpyxl.styles import Font, Alignment, PatternFill

print("Creating separate file for Tier 3 Universities (15-25)...")

# Load the comprehensive database
main_df = pd.read_excel('/Users/mac/Desktop/scrapper/UPDATED_Complete_Economics_Professors_Database.xlsx')

# List of Tier 3 universities to extract
tier3_universities = [
    "Southwest University of Finance and Economics",
    "Jinan University",
    "Beijing Jiaotong University",
    "University of International Business and Economics (UIBE)",
    "Hunan University",
    "Xi'an Jiaotong University",
    "Zhongnan University of Economics and Law",
    "Sun Yat-sen University",
    "Huazhong University of Science and Technology",
    "Shanghai Jiao Tong University",
    "Sichuan University"
]

# Map to match the names in the database
university_name_mapping = {
    "University of International Business and Economics (UIBE)": "University of International Business and Economics (UIBE)",
    "UIBE": "University of International Business and Economics (UIBE)"
}

# Extract data for these universities
tier3_data = []

for uni in tier3_universities:
    # Try exact match first
    uni_data = main_df[main_df['University Name'] == uni]

    # If no match, try partial match
    if len(uni_data) == 0:
        uni_data = main_df[main_df['University Name'].str.contains(uni.split()[0], case=False, na=False)]

    if len(uni_data) > 0:
        tier3_data.append(uni_data)

# Combine all tier 3 university data
if tier3_data:
    tier3_df = pd.concat(tier3_data, ignore_index=True)
    # Sort by University Name, then by Professor Name
    tier3_df = tier3_df.sort_values(['University Name', 'Professor Name'])
else:
    print("No data found for tier 3 universities!")
    exit()

# Create Excel file
excel_file = '/Users/mac/Desktop/scrapper/Tier3_Universities_Economics_Faculty.xlsx'

with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    tier3_df.to_excel(writer, index=False, sheet_name='Tier 3 Universities')

    workbook = writer.book
    worksheet = writer.sheets['Tier 3 Universities']

    # Adjust column widths
    worksheet.column_dimensions['A'].width = 50  # University Name
    worksheet.column_dimensions['B'].width = 30  # Professor Name
    worksheet.column_dimensions['C'].width = 70  # Position
    worksheet.column_dimensions['D'].width = 40  # Email
    worksheet.column_dimensions['E'].width = 95  # Keywords
    worksheet.column_dimensions['F'].width = 50  # Data Link

    # Format headers with color
    for cell in worksheet[1]:
        cell.font = Font(bold=True, size=11, color="FFFFFF")
        cell.alignment = Alignment(horizontal='center', vertical='center')
        cell.fill = PatternFill(start_color="2E75B6", end_color="2E75B6", fill_type="solid")

print(f"\n{'='*80}")
print("✓ TIER 3 UNIVERSITIES FILE CREATED!")
print(f"{'='*80}")
print(f"\nFile: {excel_file}")
print(f"\nTotal faculty members: {len(tier3_df)}")
print(f"\n{'='*80}")
print("BREAKDOWN BY UNIVERSITY:")
print(f"{'='*80}\n")

# University breakdown with email count
for uni in sorted(tier3_df['University Name'].unique()):
    count = len(tier3_df[tier3_df['University Name'] == uni])
    emails_available = len(tier3_df[(tier3_df['University Name'] == uni) &
                                     (tier3_df['Email'] != 'Not available') &
                                     (tier3_df['Email'] != 'Not publicly listed') &
                                     (tier3_df['Email'].notna())])
    print(f"{count:3d} faculty ({emails_available:3d} with emails) - {uni}")

# Count total emails
total_with_emails = len(tier3_df[(tier3_df['Email'] != 'Not available') &
                                  (tier3_df['Email'] != 'Not publicly listed') &
                                  (tier3_df['Email'].notna())])

print(f"\n{'='*80}")
print(f"★ TOTAL FACULTY WITH EMAIL ADDRESSES: {total_with_emails}/{len(tier3_df)}")
print(f"Email Coverage: {total_with_emails/len(tier3_df)*100:.1f}%")
print(f"{'='*80}\n")

# Show universities included
print("UNIVERSITIES INCLUDED (Tier 3):")
print("-" * 80)
for idx, uni in enumerate(sorted(tier3_df['University Name'].unique()), 15):
    print(f"{idx}. {uni}")
print(f"{'='*80}\n")
