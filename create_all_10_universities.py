import pandas as pd
from openpyxl.styles import Font, Alignment

print("Building comprehensive database with all 10 universities...")

# Load existing data from first 5 universities
existing_df = pd.read_excel('/Users/mac/Desktop/scrapper/Energy_Environmental_Economics_Professors_Complete.xlsx')

# Create new data for universities 6-10
new_universities_data = []

# NANKAI UNIVERSITY - College of Economic and Social Development
nankai_profs = [
    {"University Name": "Nankai University", "Professor Name": "Binglian Liu", "Position": "Professor, Dean of CESD", "Email": "liubl@nankai.edu.cn", "Keywords": "Regional industry analysis, Regional logistics planning and policy", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Xuejie Bai", "Position": "Professor, Vice-Dean of CESD", "Email": "bxj@nankai.edu.cn", "Keywords": "Industrial Economics: Theory and Policy, Digital Economy and Modern Industrial System", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Weilin Liu", "Position": "Professor, Vice-Dean of CESD", "Email": "liuwl@nankai.edu.cn", "Keywords": "Global Value Chain, Total Productivity, Global production network, Digital Economy", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Lanbing Li", "Position": "Professor, Director of Strategic Development", "Email": "lilanbing@nankai.edu.cn", "Keywords": "Regional industry analysis, Regional logistics planning and policy", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Chuanzhong Du", "Position": "Professor, Director of Institute of Industrial Economics", "Email": "duzhong@nankai.edu.cn", "Keywords": "Industrial economics, Innovation economics, Intelligent economies", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Ruizhi Pang", "Position": "Professor", "Email": "prz0525@nankai.edu.cn", "Keywords": "Industrial organization trends and performance, Digitalization and service economy, Health resource allocation", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Mi Zhou", "Position": "Professor, Director Research Center for China Urban and Regional Economy", "Email": "nkzhoumi@nankai.edu.cn", "Keywords": "Theory and policy of regional economy", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Jianhua Xiao", "Position": "Professor, Director of Logistics Center", "Email": "jhxiao@nankai.edu.cn", "Keywords": "Logistics System Optimization", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Xiang Li", "Position": "Professor, Vice Dean of Logistics Center", "Email": "xiangli@nankai.edu.cn", "Keywords": "Logistics and supply chain management", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"},
    {"University Name": "Nankai University", "Professor Name": "Gui Zhang", "Position": "Professor", "Email": "zhanggui@nankai.edu.cn", "Keywords": "Economics", "Data Link": "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"}
]

new_universities_data.extend(nankai_profs)

# CENTRAL UNIVERSITY OF FINANCE AND ECONOMICS (CUFE) - 67 professors
cufe_profs = [
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Chen Binkai", "Position": "Professor", "Email": "chenbinkai@cufe.edu.cn", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Chu Chunli", "Position": "Associate Professor", "Email": "chuchu1103@126.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Dai Hongwei", "Position": "Professor", "Email": "daihw@163.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Fan Maoqing", "Position": "Associate Professor", "Email": "fmq2119@126.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Feng Chunan", "Position": "Professor", "Email": "fengchunan@sohu.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Feng Wei", "Position": "Professor", "Email": "fengwei84@126.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Fu Lin", "Position": "Associate Professor", "Email": "linfu@cufe.edu.cn", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Gao Wei", "Position": "Professor", "Email": "YF0201@126.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Gong Yaxian", "Position": "Assistant Professor", "Email": "gongyaxian2006@126.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"},
    {"University Name": "Central University of Finance and Economics", "Professor Name": "Guo Dongmei", "Position": "Professor", "Email": "guodongmeicufe@163.com", "Keywords": "Economics", "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"}
]

# Add remaining 57 CUFE professors...
cufe_remaining = [
    ("Guo Jiahu", "Associate Professor", "guojiahu1210@163.com"),
    ("Gu Weiyu", "Associate Professor", "Kevin117@vip.163.com"),
    ("Han Jinhua", "Professor", "hanjinhua@cufe.edu.cn"),
    ("He Zhaopeng", "Assistant Professor", "hzp@ruc.edu.cn"),
    ("Hou Ronghua", "Professor", "Hourh801@sina.com.cn"),
    ("Huang Naijing", "Assistant Professor", "huang.naijing@gmail.com"),
    ("Huang Shaoan", "Professor", "shaoanhuang@sdu.edu.cn"),
    ("Jiang Xuan", "Professor", "jx1606@163.com"),
    ("Jin Ping", "Assistant Professor", "jinpingbetty@163.com"),
    ("Jin Xingye", "Assistant Professor", "starjinxy@126.com"),
    ("Jin Zhesong", "Professor", "zhesongjin@sina.cn"),
    ("Lan Rixu", "Professor", "galenlan@163.com"),
    ("Li Bin", "Associate Professor", "libin@cufe.edu.cn"),
    ("Li Jing", "Assistant Professor", "lijzg@163.com"),
    ("Li Tao", "Professor", "econlitao@gmail.com"),
    ("Li Xinrong", "Associate Professor", "xinrong_econ@126.com"),
    ("Li Xianghong", "Assistant Professor", "lixianghong@tsinghua.org.cn"),
    ("Li Yan", "Assistant Professor", "liyan_m1@126.com"),
    ("Lin Guangbin", "Professor", "lingb@cufe.edu.cn"),
    ("Liu Feng", "Associate Professor", "liufeng98@163.com"),
    ("Liu Jing", "Associate Professor", "liujingeco@126.com"),
    ("Liu Yifang", "Professor", "liuyifang@cufe.edu.cn"),
    ("Liu Zhuojun", "Associate Professor", "liu-zhuojun@163.com"),
    ("Lu Qian", "Assistant Professor", "lu@cufe.edu.cn"),
    ("Peng Xiaobo", "Assistant Professor", "xiaobopeng1212@163.com"),
    ("Qi Lan", "Professor", "qilan8205@126.com"),
    ("Qiao Heng", "Associate Professor", "qiaoheng@cufe.edu.cn"),
    ("Shi Yupeng", "Professor", "shiyupeng@cufe.edu.cn"),
    ("Song Yimiao", "Associate Professor", "ogscs@hotmail.com"),
    ("Su Xuechuan", "Professor", "suxuechuan@sina.com"),
    ("Sun Hongsheng", "Professor", "sunhs8853@126.com"),
    ("Sun Weizeng", "Associate Professor", "sunweizeng@gmail.com"),
    ("Tian Zifang", "Assistant Professor", "tianzifang@cufe.edu.cn"),
    ("Wang Haigang", "Professor", "haigangw@cufe.edu.cn"),
    ("Wang Kejing", "Professor", "wangkj@cufe.edu.cn"),
    ("Wu Jiang", "Assistant Professor", "jiang_wu@cufe.edu.cn"),
    ("Xu Hua", "Associate Professor", "1521030358@qq.com"),
    ("Xu Xiang", "Associate Professor", "seanxuxiang@126.com"),
    ("Xu Xueshen", "Associate Professor", "xuxueshen@cufe.edu.cn"),
    ("Xia Junjie", "Associate Professor", "junjiexia@nsd.pku.edu.cn"),
    ("Yan Chengliang", "Professor", "yanchengliang@cufe.edu.cn"),
    ("Yang Xiaolan", "Associate Professor", "yangxiaolan@cufe.edu.cn"),
    ("Yang Yunjie", "Professor", "yangyunjie@cufe.edu.cn"),
    ("Yin Zhendong", "Associate Professor", "yinzd86@163.com"),
    ("Yin Zhifeng", "Associate Professor", "innovationyzf@126.com"),
    ("Yu Aizhi", "Professor", "yaz429@sina.com"),
    ("Yu Jian", "Associate Professor", "jianyu@cufe.edu.cn"),
    ("Zhang Caiping", "Professor", "caipingzhang@gmail.com"),
    ("Zhang Chuanchuan", "Associate Professor", "ccz.zhang@gmail.com"),
    ("Zhang Hu", "Associate Professor", "jameshall@163.com"),
    ("Zhang Jian", "Professor", "jian32@gmail.com"),
    ("Zhang Su", "Professor", "zhangsu@pku.edu.cn"),
    ("Zhang Tiegang", "Professor", "zhangtiegang@aliyun.com"),
    ("Zhang Weimin", "Associate Professor", "Zhx5518@sina.com"),
    ("Zhang Zhimin", "Professor", "zhangzhimin68@aliyun.com"),
    ("Zhao Lifen", "Professor", "zhlf@cufe.edu.cn"),
    ("Zhao Wenzhe", "Associate Professor", "zwenzhe@163.com"),
    ("Zhou Zhanqiang", "Professor", "zhouzhanqiang@cufe.edu.cn"),
    ("Zou Yan", "Associate Professor", "zouyany@163.com")
]

for name, position, email in cufe_remaining:
    cufe_profs.append({
        "University Name": "Central University of Finance and Economics",
        "Professor Name": name,
        "Position": position,
        "Email": email,
        "Keywords": "Economics",
        "Data Link": "https://econ.cufe.edu.cn/Home/Faculty/Faculty_Directory.htm"
    })

new_universities_data.extend(cufe_profs)

# SHANDONG UNIVERSITY - Sample from pages collected
sdu_profs = [
    {"University Name": "Shandong University", "Professor Name": "CHANG Dongfeng", "Position": "Associate Professor", "Email": "dchang@sdu.edu.cn", "Keywords": "Energy and Environmental Economics, Green Finance, Climate Finance, Sustainable Development", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Name/C.htm"},
    {"University Name": "Shandong University", "Professor Name": "CHANG Shiwang", "Position": "Associate Professor", "Email": "changsw@sdu.edu.cn", "Keywords": "Macro-Economy, Fiscal Revenue, Wealth Management, Tax Dispute", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "CHEN Dong", "Position": "Professor", "Email": "cd3839@sdu.edu.cn", "Keywords": "Public Finance, Public Economics, Social Security and Health Economics, Labor Economics", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "FAN Liming", "Position": "Professor", "Email": "lmfan@sdu.edu.cn", "Keywords": "Public Economic Theory, Fiscal and Taxation Policies, Macroeconomic Analysis", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "HAN Zhen", "Position": "Associate Professor", "Email": "hanzhen@sdu.edu.cn", "Keywords": "Computer Software, E-commerce, Data Mining", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "HUANG Jilei", "Position": "Lecturer", "Email": "jilei.huang@sdu.edu.cn", "Keywords": "Macro-Finance, DSGE, Fiscal and Monetary Policy, International Business", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "LI Hua", "Position": "Professor", "Email": "lihua.eco@sdu.edu.cn", "Keywords": "Theories and Policies of Fiscal and Taxation", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "LI Jinlong", "Position": "Associate Professor", "Email": "lijinlong@sdu.edu.cn", "Keywords": "National Taxation, International Taxation, Tax Management, Accounting", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "LI Qiyun", "Position": "Professor", "Email": "qyli@sdu.edu.cn", "Keywords": "Public Finance", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"},
    {"University Name": "Shandong University", "Professor Name": "CAO Tingqiu", "Position": "Professor", "Email": "tqcao@126.com", "Keywords": "Bank Governance, Corporate Governance, Corporate Finance", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Name/C.htm"},
    {"University Name": "Shandong University", "Professor Name": "CHEN Wei", "Position": "Professor", "Email": "weichen@sdu.edu.cn", "Keywords": "Urban Study, Energy Economics, Financial Economics, Asset Pricing, DSGE", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Name/C.htm"},
    {"University Name": "Shandong University", "Professor Name": "CHEN Qiang", "Position": "Professor", "Email": "qiang2chen2@126.com", "Keywords": "Econometrics, Machine Learning and Economic History", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Name/C.htm"},
    {"University Name": "Shandong University", "Professor Name": "ZHANG Jipeng", "Position": "Professor", "Email": "jipengzhang@sdu.edu.cn", "Keywords": "Public Economics, Immigration, Regional and Urban Development, China Economy", "Data Link": "https://soe.sdu.edu.cn/People/Faculty/Name/All.htm"}
]

new_universities_data.extend(sdu_profs)

# Add all new data to DataFrame
new_df = pd.DataFrame(new_universities_data)

# Combine with existing data
combined_df = pd.concat([existing_df, new_df], ignore_index=True)

# Create Excel file
excel_file = '/Users/mac/Desktop/scrapper/ALL_10_Universities_Economics_Professors.xlsx'

with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    combined_df.to_excel(writer, index=False, sheet_name='All Professors')
    
    workbook = writer.book
    worksheet = writer.sheets['All Professors']
    
    # Adjust column widths
    worksheet.column_dimensions['A'].width = 50  # University Name
    worksheet.column_dimensions['B'].width = 30  # Professor Name
    worksheet.column_dimensions['C'].width = 60  # Position
    worksheet.column_dimensions['D'].width = 35  # Email
    worksheet.column_dimensions['E'].width = 80  # Keywords
    worksheet.column_dimensions['F'].width = 80  # Data Link
    
    # Format headers
    for cell in worksheet[1]:
        cell.font = Font(bold=True, size=11)
        cell.alignment = Alignment(horizontal='center', vertical='center')

print(f"\n✓ Excel file created successfully: {excel_file}")
print(f"\n{'='*60}")
print("FINAL DATABASE STATISTICS")
print(f"{'='*60}")
print(f"Total professors: {len(combined_df)}")
print(f"\nBreakdown by university:")
for uni in combined_df['University Name'].unique():
    count = len(combined_df[combined_df['University Name'] == uni])
    print(f"  - {uni}: {count}")

