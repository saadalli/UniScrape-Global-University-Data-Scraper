import pandas as pd
from openpyxl.styles import Font, Alignment

print("Building FINAL comprehensive database with all universities...")

# Load existing 10 universities data
existing_df = pd.read_excel('/Users/mac/Desktop/scrapper/ALL_10_Universities_Economics_Professors.xlsx')

# Add new universities (11-16)
new_data = []

# TONGJI UNIVERSITY - Economics and Finance Department
tongji_econ_finance = [
    ("CHEN Weizhong", "Professor"),
    ("DING Jing", "Associate Research Fellow"),
    ("FENG Xiao", "Professor"),
    ("GUO Ying", "Associate Professor"),
    ("HAO Fengxia", "Associate Professor"),
    ("HU Jing", "Associate Professor"),
    ("Jaesun Lee", "Assistant Professor"),
    ("Kenneth A. Kim", "Professor"),
    ("LI Defu", "Associate Professor"),
    ("LI Haiying", "Lecturer")
]

for name, position in tongji_econ_finance:
    new_data.append({
        "University Name": "Tongji University",
        "Professor Name": name,
        "Position": f"{position} - Economics and Finance Department",
        "Email": "Not available",
        "Keywords": "Economics, Finance",
        "Data Link": "https://sem.tongji.edu.cn/semen/category/faculty-cv/faculty-by-department"
    })

# JINAN UNIVERSITY - Institute for Economic and Social Research (IESR)
jinan_iesr = [
    {"name": "Shu Cai", "position": "Professor", "keywords": "Development Economics, Labor Economics"},
    {"name": "Shiyu Bo", "position": "Professor", "keywords": "Development Economics, Political Economy, Urban Economics, Regional Economics"},
    {"name": "Siyu Chen", "position": "Tenured Associate Professor", "keywords": "Labor Economics, Environmental Economics, Financial Economics"},
    {"name": "Weili Chen", "position": "Assistant Professor", "keywords": "International Trade, Innovation, Intellectual Property Rights"},
    {"name": "Xiaomeng Cui", "position": "Professor", "keywords": "Environmental Economics, Agricultural Economics, Resource Economics"},
    {"name": "Shuaizhang Feng", "position": "Professor, Dean", "keywords": "Labor Economics"},
    {"name": "Yujie Han", "position": "Tenured Associate Professor", "keywords": "Education Economics, Development Economics, Agricultural Economics, Labor Economics"},
    {"name": "Chengzheng Li", "position": "Tenured Associate Professor", "keywords": "Agricultural Economics, Resource Economics, Development Economics"},
    {"name": "Shujuan Li", "position": "Tenured Associate Professor", "keywords": "Political Economy, Development Economics, Environmental Economics"},
    {"name": "Ke Liu", "position": "Assistant Professor", "keywords": "Industrial Organization, Game Theory"},
    {"name": "Kaixin Liu", "position": "Assistant Professor", "keywords": "Labor Economics, Public Economics, Applied Economics, Inequality"},
    {"name": "Cong Liu", "position": "Tenured Associate Professor", "keywords": "Economic History, Development Economics"},
    {"name": "Shimeng Liu", "position": "Tenured Associate Professor", "keywords": "Urban and Real Estate Economics, Labor Economics, Chinese Economy"},
    {"name": "Jingliang Lu", "position": "Tenured Associate Professor, Associate Dean", "keywords": "Labor Economics"}
]

for prof in jinan_iesr:
    new_data.append({
        "University Name": "Jinan University",
        "Professor Name": prof["name"],
        "Position": prof["position"],
        "Email": "iesr@jnu.edu.cn",
        "Keywords": prof["keywords"],
        "Data Link": "https://iesr.jnu.edu.cn/Faculty/list.htm"
    })

# Create DataFrame for new data
new_df = pd.DataFrame(new_data)

# Combine all data
final_df = pd.concat([existing_df, new_df], ignore_index=True)

# Create final Excel file
excel_file = '/Users/mac/Desktop/scrapper/FINAL_Complete_Economics_Professors_Database.xlsx'

with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    final_df.to_excel(writer, index=False, sheet_name='All Professors')
    
    workbook = writer.book
    worksheet = writer.sheets['All Professors']
    
    # Adjust column widths
    worksheet.column_dimensions['A'].width = 50  # University Name
    worksheet.column_dimensions['B'].width = 30  # Professor Name
    worksheet.column_dimensions['C'].width = 65  # Position
    worksheet.column_dimensions['D'].width = 35  # Email
    worksheet.column_dimensions['E'].width = 90  # Keywords
    worksheet.column_dimensions['F'].width = 80  # Data Link
    
    # Format headers
    for cell in worksheet[1]:
        cell.font = Font(bold=True, size=11)
        cell.alignment = Alignment(horizontal='center', vertical='center')

print(f"\n{'='*70}")
print("✓ FINAL COMPREHENSIVE DATABASE CREATED SUCCESSFULLY!")
print(f"{'='*70}")
print(f"\nFile: {excel_file}")
print(f"\nTotal professors: {len(final_df)}")
print(f"\n{'='*70}")
print("COMPLETE BREAKDOWN BY UNIVERSITY:")
print(f"{'='*70}")

for uni in sorted(final_df['University Name'].unique()):
    count = len(final_df[final_df['University Name'] == uni])
    print(f"{count:3d} professors - {uni}")

print(f"{'='*70}")

