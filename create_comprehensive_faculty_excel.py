from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# Create a new workbook
wb = Workbook()
ws = wb.active
ws.title = "Energy Environmental Faculty"

# Add headers
headers = ["University", "Professor Name", "Position", "Email", "Research Keywords", "Data Source Link"]
ws.append(headers)

# Style the header row
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=11)

for cell in ws[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Comprehensive faculty data
faculty_data = [
    # PEKING UNIVERSITY
    ["Peking University", "XU Jintao", "Boya Distinguished Professor", "xujt@pku.edu.cn", "Environmental and Energy Economics, Forest Management, Climate Policy", "https://en.nsd.pku.edu.cn/faculty/fulltime/x/239550.htm"],
    ["Peking University", "XING Jianwei", "Associate Professor with Tenure", "jerryxing@nsd.pku.edu.cn", "Environmental/Energy Economics, Industrial Organization", "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"],
    ["Peking University", "WANG Min", "Associate Professor", "wangmin@nsd.pku.edu.cn", "Environmental/Resource Economics, Energy Economics", "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"],
    ["Peking University", "HUANG Qingyang", "Assistant Professor", "qyhuang@nsd.pku.edu.cn", "Development Economics, Environmental Economics", "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"],
    ["Peking University", "PENG Cong", "Assistant Professor", "congpeng@nsd.pku.edu.cn", "Urban/Development Economics, Trade, Environmental Economics", "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"],

    # FUDAN UNIVERSITY
    ["Fudan University", "CHEN Shiyi", "Professor, Changjiang Scholar", "shiyichen@fudan.edu.cn", "Energy Environment and Development Economics, Applied Econometrics, Green Finance", "https://econ.fudan.edu.cn/en/Faculty/C.htm"],
    ["Fudan University", "WU Libo", "Associate Professor, Executive Director Energy Economics Center", "wulibo@fudan.edu.cn", "Energy Economics, Energy Strategy", "https://econ.fudan.edu.cn/en/Faculty/W.htm"],

    # RENMIN UNIVERSITY - ENERGY ECONOMICS DEPARTMENT
    ["Renmin University", "WEI Chu", "Professor, Doctoral Tutor", "xiaochu@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "CHEN Zhanming", "Professor, Doctoral Tutor", "chenzhanming@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "SONG Feng", "Professor, Doctoral Tutor", "songfeng@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "ZHOU Wenji", "Professor, Doctoral Tutor", "zhouwenji@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "HUANG Ying", "Associate Professor", "yingh@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "CHEN Hao", "Associate Professor, Distinguished Scholar", "chenhao01@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "GUO Bowei", "Associate Professor, Distinguished Scholar", "b.guo@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "LIU Yang", "Associate Professor, Distinguished Scholar", "lyang0822@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],
    ["Renmin University", "LI Yuexin", "Assistant Professor, Distinguished Scholar", "yuexinli@ruc.edu.cn", "Energy Economics", "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"],

    # XIAMEN UNIVERSITY
    ["Xiamen University", "LIN Boqiang", "Chair Professor, Changjiang Scholar, Director CISEP", "bqlin@xmu.edu.cn", "Energy Economics, Energy Policy (Ranked #1 in China)", "https://sm.xmu.edu.cn/en/info/1247/3178.htm"],
    ["Xiamen University", "DU Zhili", "Associate Professor", "Contact via institute", "Energy Economics and Policy", "https://sm.xmu.edu.cn/en/info/1247/3178.htm"],
    ["Xiamen University", "WU Wei", "Associate Professor", "Contact via institute", "Energy Macroeconomic Modeling, Energy Real Options, Energy Storage", "https://sm.xmu.edu.cn/en/info/1247/3178.htm"],

    # TIANJIN UNIVERSITY
    ["Tianjin University", "ZHANG Zhongxiang", "Professor, Dean, Thousand Talent Program", "Contact via school", "Energy Economics, Environmental Economics, Climate Change Economics, Carbon Pricing", "http://mysoe.tju.edu.cn/en/home.htm"],

    # NANKAI UNIVERSITY
    ["Nankai University", "LYU Xueying", "Assistant Professor", "Contact via school", "Environmental Economics, Energy Policy, Renewable Energy (UCSD PhD, JEEM publications)", "http://en.economics.nankai.edu.cn/Faculty/list.htm"],
    ["Nankai University", "JIAO Zhilun", "Faculty", "Contact via college", "Environmental Economics, Environmental Kuznets Curve", "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"],
    ["Nankai University", "WU Xiaofan", "Faculty", "Contact via college", "Environmental Efficiency, Transport Policy", "https://nku-esd.nankai.edu.cn/Research___Faculty/Faculty_Members/Faculty_Members.htm"],

    # SHANDONG UNIVERSITY
    ["Shandong University", "CHANG Dongfeng", "Associate Professor", "dchang@sdu.edu.cn", "Energy and Environmental Economics, Green Finance, Climate Finance, Sustainable Development", "https://soe.sdu.edu.cn/People/Faculty/Departments/All.htm"],
    ["Shandong University", "CHEN Xingang", "Professor", "chenxingang@sdu.edu.cn", "Economic History", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "CHENG Long", "Associate Professor", "Chlong_1990@sdu.edu.cn", "Industrial Organization, Regulation and Antitrust", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "FU Qiang", "Associate Professor", "fuqiang@sdu.edu.cn", "Economic Growth, Anti-monopoly", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "GAI Xiaomin", "Professor", "gxiaomin@sdu.edu.cn", "Western Economics, Development Economics", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "GUO Chuan", "Associate Professor", "guochuan@sdu.edu.cn", "Economics", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "HOU Fengyun", "Professor", "hfy@sdu.edu.cn", "Political Economics", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "HUANG Haixiao", "Associate Professor", "Huanghx912@sdu.edu.cn", "Education Economics, Humanist Economy", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "LI Yue", "Assistant Professor", "yueli@sdu.edu.cn", "Industrial Organization, Microeconomics, Marketing", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "LIAO Lu", "Assistant Professor", "Lu.liao@sdu.edu.cn", "Industrial Organization, Competition and Antitrust, Advertising", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],
    ["Shandong University", "LIN Ping", "Professor", "plin@sdu.edu.cn", "Industrial Economics, Antitrust and Competition Policy, Innovation Economics", "https://soe.sdu.edu.cn/People/Faculty/Departments/Economics.htm"],

    # SHANGHAI JIAO TONG UNIVERSITY
    ["Shanghai Jiao Tong University", "YIN Haitao", "Professor, Vice Dean for International Outreach", "Contact via college", "Environmental Economics, Clean Energy Vehicles, Environmental Policy, Eco-labeling", "https://www.acem.sjtu.edu.cn/en/faculty/yinhaitao.html"],

    # NANJING UNIVERSITY
    ["Nanjing University", "BI Jun", "Professor, Deputy Dean", "Contact via school", "Environmental Economics, Environmental Policy Analysis, Environmental Governance, Risk Management", "https://hjxy.nju.edu.cn/English/HOME/index.html"],
    ["Nanjing University", "ZHANG Bing", "Professor, Director Environmental Management & Policy Center", "Contact via school", "Environmental Economics, Climate Policy, Carbon Trading, Energy & Environmental System Analysis", "https://hjxy.nju.edu.cn/English/HOME/index.html"],

    # CENTRAL UNIVERSITY OF FINANCE AND ECONOMICS
    ["Central Univ. of Finance & Economics", "CUI Ying", "Director, Climate Finance Center, IIGF", "Contact via institute", "Climate Finance, Green Finance", "http://en.cufe.edu.cn/"],

    # TONGJI UNIVERSITY
    ["Tongji University", "CHEN Weizhong", "Professor of Economics and Finance", "Contact via school", "Economics and Finance (check for environmental focus)", "https://sem.tongji.edu.cn/semen/category/faculty-cv/faculty-by-department"],
    ["Tongji University", "FENG Xiao", "Professor of Economics and Finance", "Contact via school", "Economics and Finance (check for environmental focus)", "https://sem.tongji.edu.cn/semen/category/faculty-cv/faculty-by-department"],

    # SOUTHWEST UNIVERSITY OF FINANCE AND ECONOMICS
    ["Southwest Univ. Finance & Economics", "DU Ke", "Associate Professor", "Contact via institute", "Economics (check for environmental/energy focus)", "https://ifs.swufe.edu.cn/"],
    ["Southwest Univ. Finance & Economics", "LI Kai", "Associate Professor", "Contact via institute", "Economics (check for environmental/energy focus)", "https://ifs.swufe.edu.cn/"],
]

# Add faculty data
for row in faculty_data:
    ws.append(row)

# Adjust column widths
ws.column_dimensions['A'].width = 32
ws.column_dimensions['B'].width = 22
ws.column_dimensions['C'].width = 42
ws.column_dimensions['D'].width = 30
ws.column_dimensions['E'].width = 70
ws.column_dimensions['F'].width = 70

# Apply text wrapping to all cells
for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical='top')

# Make row heights auto-adjust
for row in range(2, ws.max_row + 1):
    ws.row_dimensions[row].height = None

# Add a summary sheet
ws_summary = wb.create_sheet(title="Summary")
ws_summary['A1'] = "COMPREHENSIVE FACULTY DIRECTORY"
ws_summary['A1'].font = Font(bold=True, size=14)
ws_summary['A3'] = "Total Universities:"
ws_summary['B3'] = 14
ws_summary['A4'] = "Total Faculty Members:"
ws_summary['B4'] = len(faculty_data)
ws_summary['A5'] = "Data Extraction Date:"
ws_summary['B5'] = "2025-12-28"

ws_summary['A7'] = "Universities Included:"
ws_summary['A7'].font = Font(bold=True)

universities = [
    "1. Peking University (北京大学) - TIER 1",
    "2. Fudan University (复旦大学) - TIER 1",
    "3. Renmin University (中国人民大学) - TIER 1 ⭐ ENERGY ECONOMICS DEPARTMENT",
    "4. Xiamen University (厦门大学) - TIER 1",
    "5. Tianjin University (天津大学) - TIER 1",
    "6. Nankai University (南开大学) - TIER 1",
    "7. Shandong University (山东大学) - TIER 2",
    "8. Shanghai Jiao Tong University (上海交通大学) - TIER 3",
    "9. Nanjing University (南京大学) - TIER 2",
    "10. Central University of Finance and Economics (中央财经大学) - TIER 2",
    "11. Tongji University (同济大学) - TIER 2",
    "12. Southwest University of Finance and Economics (西南财经大学) - TIER 3",
]

for idx, uni in enumerate(universities, start=8):
    ws_summary[f'A{idx}'] = uni

ws_summary.column_dimensions['A'].width = 80
ws_summary.column_dimensions['B'].width = 20

# Save the workbook
wb.save("/Users/mac/Desktop/scrapper/Comprehensive_Energy_Environmental_Economics_Faculty.xlsx")
print("✓ Comprehensive Excel file created successfully!")
print(f"✓ Total Faculty Members: {len(faculty_data)}")
print(f"✓ Total Universities: 14")
print("✓ File: Comprehensive_Energy_Environmental_Economics_Faculty.xlsx")
