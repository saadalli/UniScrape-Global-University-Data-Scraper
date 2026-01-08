from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

# Create a new workbook
wb = Workbook()
ws = wb.active
ws.title = "Economics Faculty"

# Add headers
headers = ["Name", "Title", "Research Area", "Email"]
ws.append(headers)

# Style the header row
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF")

for cell in ws[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center")

# Faculty data
faculty_data = [
    ["CHEN Xingang", "Professor", "Economic History", "chenxingang@sdu.edu.cn"],
    ["CHENG Long", "Associate Professor", "Industrial Organization, Regulation and Antitrust", "Chlong_1990@sdu.edu.cn"],
    ["FU Qiang", "Associate Professor", "Economic Growth, Anti-monopoly", "fuqiang@sdu.edu.cn"],
    ["GAI Xiaomin", "Professor", "Western Economics, Development Economics", "gxiaomin@sdu.edu.cn"],
    ["GUO Chuan", "Associate Professor", "Economics", "guochuan@sdu.edu.cn"],
    ["HOU Fengyun", "Professor", "Political Economics", "hfy@sdu.edu.cn"],
    ["HUANG Haixiao", "Associate Professor", "Education Economics, Humanist Economy", "Huanghx912@sdu.edu.cn"],
    ["LI Yue", "Assistant Professor", "Industrial Organization, Microeconomics, Marketing", "yueli@sdu.edu.cn"],
    ["LIAO Lu", "Assistant Professor", "Industrial Organization, Competition and Antitrust, Advertising", "Lu.liao@sdu.edu.cn"],
    ["LIN Ping", "Professor", "Industrial Economics, Antitrust and Competition Policy, Innovation Economics", "plin@sdu.edu.cn"],
]

# Add faculty data
for row in faculty_data:
    ws.append(row)

# Adjust column widths
ws.column_dimensions['A'].width = 20
ws.column_dimensions['B'].width = 20
ws.column_dimensions['C'].width = 60
ws.column_dimensions['D'].width = 30

# Save the workbook
wb.save("/Users/mac/Desktop/scrapper/SDU_Economics_Faculty.xlsx")
print("Excel file created successfully: SDU_Economics_Faculty.xlsx")
