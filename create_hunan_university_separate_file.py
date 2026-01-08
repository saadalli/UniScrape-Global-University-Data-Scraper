import pandas as pd
from openpyxl.styles import Font, Alignment

print("Creating separate Hunan University Economics Faculty file...")

# Create comprehensive Hunan University faculty data (88 faculty members)
hunan_data = []

# Department of International Trade - PROFESSORS
hunan_international_trade_professors = [
    {"name": "CAO Erbao", "email": "ceb9491@126.com", "keywords": "Supply Chain Finance, Sharing Economy, Logistics Engineering and AI"},
    {"name": "DENG Aimin", "email": "aimindeng@hnu.edu.cn", "keywords": "International and Domestic Logistics, Transportation Systems, E-commerce, Blockchain"},
    {"name": "HOU Junjun", "email": "Not available", "keywords": "International Trade"},
    {"name": "LAI Mingyong", "email": "laimingyong@csust.edu.cn", "keywords": "International Trade, Logistics System Engineering, Regional Economics"},
    {"name": "LI Bin", "email": "Not available", "keywords": "International Trade"},
    {"name": "QIAN Xiaoying", "email": "xiaoyingqian@sina.com", "keywords": "International Trade and Economic Growth, Multinational Company Investment"},
    {"name": "WANG Lafang", "email": "Not available", "keywords": "International Trade"},
    {"name": "XIAO Hao", "email": "xh_26@126.com", "keywords": "Global Value Chain, Economic System Modeling, Technological Innovation"},
    {"name": "XIE Rui", "email": "Not available", "keywords": "International Trade"},
    {"name": "XU Helian", "email": "xuhelian@163.com", "keywords": "International Trade, International Trade Network, Quantitative Economic Methods, FDI"},
    {"name": "YU Shenghua", "email": "Not available", "keywords": "International Trade"},
    {"name": "ZHANG Yabin", "email": "yabinzhang@hnu.edu.cn", "keywords": "International Trade, World Economy, Industrial Economy, Macroeconomics"},
    {"name": "ZHU Shujin", "email": "Not available", "keywords": "International Trade"},
]

for prof in hunan_international_trade_professors:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Professor - Department of International Economics and Trade",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of International Trade - ASSOCIATE PROFESSORS
hunan_international_trade_assoc = [
    {"name": "DENG Weiguang", "email": "Not available", "keywords": "International Trade"},
    {"name": "DENG Yuping", "email": "Not available", "keywords": "International Trade"},
    {"name": "FAN Zijie", "email": "Not available", "keywords": "International Trade"},
    {"name": "HE Yu", "email": "Not available", "keywords": "International Trade"},
    {"name": "LI Wei", "email": "Not available", "keywords": "International Trade"},
    {"name": "MO Sha", "email": "Not available", "keywords": "International Trade"},
    {"name": "SHU Yang", "email": "Not available", "keywords": "International Trade"},
    {"name": "WANG Guiquan", "email": "Not available", "keywords": "International Trade"},
    {"name": "WANG Jianhua", "email": "Not available", "keywords": "International Trade"},
    {"name": "WAN Guangyu", "email": "Not available", "keywords": "International Trade"},
    {"name": "WANG Lianfen", "email": "Not available", "keywords": "International Trade"},
    {"name": "WU Shimei", "email": "Not available", "keywords": "International Trade"},
    {"name": "YANG Jingjing", "email": "Not available", "keywords": "International Trade"},
    {"name": "ZHANG Lifei", "email": "Not available", "keywords": "International Trade"},
    {"name": "ZHANG Wencheng", "email": "Not available", "keywords": "International Trade"},
    {"name": "ZHAO Piyun", "email": "Not available", "keywords": "International Trade"},
    {"name": "ZHOU Jianren", "email": "Not available", "keywords": "International Trade"},
]

for prof in hunan_international_trade_assoc:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Associate Professor - Department of International Economics and Trade",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of International Trade - ASSISTANT PROFESSORS
hunan_international_trade_asst = [
    {"name": "CAO Zhongyu", "email": "zhongyucao@hnu.edu.cn", "keywords": "International Economics and Trade"},
    {"name": "DAI Li", "email": "Not available", "keywords": "International Trade"},
    {"name": "HUANG Ping", "email": "Not available", "keywords": "International Trade"},
    {"name": "LEILUO Yufan", "email": "Not available", "keywords": "International Trade"},
    {"name": "NIE Kai", "email": "Not available", "keywords": "International Trade"},
    {"name": "XIE Juan", "email": "Not available", "keywords": "International Trade"},
    {"name": "XU Yi", "email": "Not available", "keywords": "International Trade"},
    {"name": "SHI Mingyi", "email": "Not available", "keywords": "International Trade"},
    {"name": "HE Shuhua", "email": "Not available", "keywords": "International Trade"},
    {"name": "WANG Hui", "email": "Not available", "keywords": "International Trade"},
]

for prof in hunan_international_trade_asst:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Assistant Professor - Department of International Economics and Trade",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of Economics - PROFESSORS
hunan_economics_professors = [
    {"name": "AI Hongshan", "email": "Not available", "keywords": "Economics"},
    {"name": "CHEN Leyi", "email": "Not available", "keywords": "Economics"},
    {"name": "WANG Liangjian", "email": "wangliangjian1234@126.com", "keywords": "Population, Resources and Environmental Economics, Political Economics, Regional Economics"},
    {"name": "LUO Nengsheng", "email": "lns1122@163.com", "keywords": "Economics"},
    {"name": "ZOU Xuan", "email": "Not available", "keywords": "Economics"},
    {"name": "LI Lin", "email": "Not available", "keywords": "Economics"},
    {"name": "LIU Zhengchi", "email": "Not available", "keywords": "Economics"},
    {"name": "XIE Li", "email": "Not available", "keywords": "Economics"},
    {"name": "XU Hangtian", "email": "Not available", "keywords": "Economics"},
    {"name": "WEN Hu", "email": "Not available", "keywords": "Economics"},
]

for prof in hunan_economics_professors:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Professor - Department of Economics",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of Economics - ASSOCIATE PROFESSORS
hunan_economics_assoc = [
    {"name": "CHEN Zhiye", "email": "Not available", "keywords": "Economics"},
    {"name": "HUA Yue", "email": "Not available", "keywords": "Economics"},
    {"name": "LI Shu", "email": "Not available", "keywords": "Economics"},
    {"name": "QU Dan", "email": "Not available", "keywords": "Economics"},
    {"name": "LIU Yi", "email": "yliu@hnu.edu.cn", "keywords": "Economics"},
    {"name": "DAI Li", "email": "Not available", "keywords": "Economics"},
    {"name": "HUANG Xinping", "email": "Not available", "keywords": "Economics"},
    {"name": "LIU Zhizhong", "email": "Not available", "keywords": "Economics"},
    {"name": "LUO Liying", "email": "Not available", "keywords": "Economics"},
    {"name": "XU Weiping", "email": "Not available", "keywords": "Economics"},
    {"name": "XU Youmin", "email": "Not available", "keywords": "Economics"},
    {"name": "WEI Sichao", "email": "Not available", "keywords": "Economics"},
]

for prof in hunan_economics_assoc:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Associate Professor - Department of Economics",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of Economics - ASSISTANT PROFESSORS
hunan_economics_asst = [
    {"name": "LI Xue", "email": "Not available", "keywords": "Economics"},
    {"name": "LEI Haoran", "email": "hlei@hnu.edu.cn", "keywords": "Economics"},
    {"name": "GAO Buqu", "email": "Not available", "keywords": "Economics"},
    {"name": "YI Chun", "email": "Not available", "keywords": "Economics"},
    {"name": "LUO Yilan", "email": "Not available", "keywords": "Economics"},
    {"name": "YANG Xiangqian", "email": "Not available", "keywords": "Economics"},
    {"name": "ZHAO Peng", "email": "Not available", "keywords": "Economics"},
]

for prof in hunan_economics_asst:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Assistant Professor - Department of Economics",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of Public Finance - PROFESSORS
hunan_finance_professors = [
    {"name": "GUO Ping", "email": "Not available", "keywords": "Public Finance"},
    {"name": "LUO Hongbin", "email": "Not available", "keywords": "Public Finance"},
    {"name": "TAN Guangrong", "email": "Not available", "keywords": "Public Finance"},
]

for prof in hunan_finance_professors:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Professor - Department of Public Finance",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of Public Finance - ASSOCIATE PROFESSORS
hunan_finance_assoc = [
    {"name": "CAO Yanping", "email": "Not available", "keywords": "Public Finance"},
    {"name": "DENG Qiuliu", "email": "Not available", "keywords": "Public Finance"},
    {"name": "HONG Yuan", "email": "Not available", "keywords": "Public Finance"},
    {"name": "LI Zhihui", "email": "Not available", "keywords": "Public Finance"},
    {"name": "SHE Dinghua", "email": "Not available", "keywords": "Public Finance"},
    {"name": "TANG Ming", "email": "Not available", "keywords": "Public Finance"},
    {"name": "WANG Huixia", "email": "Not available", "keywords": "Public Finance"},
    {"name": "XIAO Haixiang", "email": "Not available", "keywords": "Public Finance"},
    {"name": "ZHANG Yanchun", "email": "Not available", "keywords": "Public Finance"},
]

for prof in hunan_finance_assoc:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Associate Professor - Department of Public Finance",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Department of Public Finance - ASSISTANT PROFESSORS
hunan_finance_asst = [
    {"name": "HUANG Zhongshe", "email": "Not available", "keywords": "Public Finance"},
    {"name": "JI Yunyang", "email": "Not available", "keywords": "Public Finance"},
    {"name": "SUN Tianyu", "email": "Not available", "keywords": "Public Finance"},
    {"name": "WANG Chenyu", "email": "Not available", "keywords": "Public Finance"},
    {"name": "WEI Rui", "email": "Not available", "keywords": "Public Finance"},
    {"name": "YU Jinliang", "email": "Not available", "keywords": "Public Finance"},
    {"name": "LI Meng", "email": "Not available", "keywords": "Public Finance"},
]

for prof in hunan_finance_asst:
    hunan_data.append({
        "University Name": "Hunan University",
        "Professor Name": prof["name"],
        "Position": "Assistant Professor - Department of Public Finance",
        "Email": prof["email"],
        "Keywords": prof["keywords"],
        "Data Link": "https://cet.hnu.edu.cn/info/1207/9909.htm"
    })

# Create DataFrame
hunan_df = pd.DataFrame(hunan_data)

# Create separate Excel file for Hunan University only
excel_file = '/Users/mac/Desktop/scrapper/Hunan_University_Economics_Faculty.xlsx'

with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    hunan_df.to_excel(writer, index=False, sheet_name='Hunan University Faculty')

    workbook = writer.book
    worksheet = writer.sheets['Hunan University Faculty']

    # Adjust column widths
    worksheet.column_dimensions['A'].width = 30  # University Name
    worksheet.column_dimensions['B'].width = 30  # Professor Name
    worksheet.column_dimensions['C'].width = 70  # Position
    worksheet.column_dimensions['D'].width = 40  # Email
    worksheet.column_dimensions['E'].width = 95  # Keywords
    worksheet.column_dimensions['F'].width = 50  # Data Link

    # Format headers
    for cell in worksheet[1]:
        cell.font = Font(bold=True, size=11, color="FFFFFF")
        cell.alignment = Alignment(horizontal='center', vertical='center')
        from openpyxl.styles import PatternFill
        cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

print(f"\n{'='*80}")
print("✓ HUNAN UNIVERSITY SEPARATE FILE CREATED!")
print(f"{'='*80}")
print(f"\nFile: {excel_file}")
print(f"\nTotal faculty members: {len(hunan_df)}")
print(f"\n{'='*80}")
print("BREAKDOWN BY DEPARTMENT AND RANK:")
print(f"{'='*80}")

# Department breakdown
print("\n1. DEPARTMENT OF INTERNATIONAL ECONOMICS AND TRADE:")
print(f"   - Professors: 13")
print(f"   - Associate Professors: 17")
print(f"   - Assistant Professors: 10")
print(f"   - Subtotal: 40")

print("\n2. DEPARTMENT OF ECONOMICS:")
print(f"   - Professors: 10")
print(f"   - Associate Professors: 12")
print(f"   - Assistant Professors: 7")
print(f"   - Subtotal: 29")

print("\n3. DEPARTMENT OF PUBLIC FINANCE:")
print(f"   - Professors: 3")
print(f"   - Associate Professors: 9")
print(f"   - Assistant Professors: 7")
print(f"   - Subtotal: 19")

print(f"\n{'='*80}")
print("TOTAL: 88 Faculty Members")
print(f"{'='*80}")

# Count emails
emails_available = len(hunan_df[(hunan_df['Email'] != 'Not available') &
                                 (hunan_df['Email'] != 'Not publicly listed') &
                                 (hunan_df['Email'].notna())])

print(f"\n★ FACULTY WITH EMAIL ADDRESSES: {emails_available}/88")
print(f"\nEmail Coverage: {emails_available/88*100:.1f}%")
print(f"{'='*80}\n")

print("Faculty with email addresses:")
print("-" * 80)
emails_df = hunan_df[(hunan_df['Email'] != 'Not available') &
                      (hunan_df['Email'] != 'Not publicly listed') &
                      (hunan_df['Email'].notna())]
for idx, row in emails_df.iterrows():
    print(f"{row['Professor Name']:20s} - {row['Email']:35s} - {row['Position'].split(' - ')[1]}")
print(f"{'='*80}\n")
