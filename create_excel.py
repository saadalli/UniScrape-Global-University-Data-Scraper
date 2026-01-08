import pandas as pd

# Create data structure for all professors
professors_data = [
    # PEKING UNIVERSITY
    {
        "Professor Name": "XING Jianwei",
        "Position": "Associate Professor with Tenure",
        "Email": "jerryxing@nsd.pku.edu.cn",
        "Keywords": "Environmental and Energy Economics, Empirical Industrial Organization, Applied Microeconomics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "Professor Name": "WANG Min",
        "Position": "Associate Professor of Economics",
        "Email": "wangmin@nsd.pku.edu.cn",
        "Keywords": "Environmental and Resource Economics, Energy Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "Professor Name": "XU Jintao",
        "Position": "Peking University Boya Distinguished Professor, Director of China Center for Energy and Development",
        "Email": "xujt@pku.edu.cn",
        "Keywords": "Environmental and Energy Economics, Comparative forest management, Carbon economics, Co-editor Environment and Development Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm; https://www.ghd.pku.edu.cn/English/People/Faculty"
    },

    # FUDAN UNIVERSITY
    {
        "Professor Name": "CHEN Shiyi",
        "Position": "Professor, Changjiang Scholar, Director of Center for Sustainable Development Studies",
        "Email": "shiyichen@fudan.edu.cn",
        "Keywords": "Energy environment and development economics, Applied econometrics, Economic transformation and finance development, Green finance",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All.htm; https://econ.fudan.edu.cn/en/Faculty/C.htm"
    },
    {
        "Professor Name": "WU Libo",
        "Position": "Professor, Executive Deputy Director of Center for Energy Economy and Strategic Studies",
        "Email": "wulibo@fudan.edu.cn",
        "Keywords": "Environmental and climate change economics, Energy and power market economics, Energy policy, Climate change international negotiation, Digital transformation",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/W/1.htm"
    },
    {
        "Professor Name": "WU Jianfeng",
        "Position": "Faculty Member",
        "Email": "wujianfeng@fudan.edu.cn",
        "Keywords": "Urban and Regional Economics, Real Estate Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/W/1.htm"
    },
    {
        "Professor Name": "WANG Yongqian",
        "Position": "Faculty Member",
        "Email": "yongqiwang@fudan.edu.cn",
        "Keywords": "Chinese Economy, Development Economics, Microeconomic Theory",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/W/1.htm"
    },

    # RENMIN UNIVERSITY
    {
        "Professor Name": "WEI Chu",
        "Position": "Professor (Full), Doctoral Tutor, Distinguished Scholar - Department of Energy Economics",
        "Email": "chenzhanming@ruc.edu.cn",
        "Keywords": "Energy Economics, Environmental Economics, Applied Econometrics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm; https://www.researchgate.net/profile/Chu-Wei"
    },
    {
        "Professor Name": "CHEN Zhanming",
        "Position": "Professor, Doctoral Tutor, Distinguished Scholar - Department of Energy Economics",
        "Email": "chenzhanming@ruc.edu.cn",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "Professor Name": "SONG Feng",
        "Position": "Professor, Doctoral Tutor, Distinguished Scholar - Department of Energy Economics",
        "Email": "songfeng@ruc.edu.cn",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "Professor Name": "ZHOU Wenji",
        "Position": "Associate Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "zhouwenji@ruc.edu.cn",
        "Keywords": "Energy Economics, Published in Energy Economics journal",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm; https://scholar.google.com/citations?user=pRfO8lYAAAAJ"
    },
    {
        "Professor Name": "GUO Bowei",
        "Position": "Associate Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "b.guo@ruc.edu.cn",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm; https://sites.google.com/view/bowei-guo/home"
    },

    # XIAMEN UNIVERSITY
    {
        "Professor Name": "LIN Boqiang (Boqiang Lin)",
        "Position": "Chair Professor, Changjiang Scholar, Dean of China Institute for Studies in Energy Policy, #1 in China #4 globally in energy economics",
        "Email": "Not publicly listed",
        "Keywords": "Energy Economics and Policy, Environmental Sustainability, Renewable Energy, Climate Policy, Carbon markets, Former Asian Development Bank Principal Energy Economist",
        "Data Link": "https://sm.xmu.edu.cn/en/info/1247/3178.htm; https://www.researchgate.net/profile/Boqiang-Lin"
    },
    {
        "Professor Name": "CHEN Ying",
        "Position": "Assistant Professor of Economics",
        "Email": "Not publicly listed",
        "Keywords": "Urban Economics, Environmental Economics",
        "Data Link": "https://yingnehc.com/"
    },

    # TIANJIN UNIVERSITY
    {
        "Professor Name": "ZHANG Zhongxiang (ZhongXiang Zhang)",
        "Position": "Founding Dean and Distinguished University Professor, Director of China Academy of Energy, Environmental and Industrial Economics",
        "Email": "Available via institutional directory",
        "Keywords": "Energy Economics, Carbon Pricing and Markets, Climate Change Policy, Energy Price Reform, Low-carbon Economy Transitions, 400+ publications, Editor of Environmental Economics and Policy Studies",
        "Data Link": "http://mysoe.tju.edu.cn/en/home.htm; https://www.researchgate.net/profile/Zhongxiang-Zhang-2; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2741929"
    }
]

# Create DataFrame
df = pd.DataFrame(professors_data)

# Create Excel file with formatting
excel_file = '/Users/mac/Desktop/scrapper/Energy_Environmental_Economics_Professors.xlsx'

# Write to Excel
with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    df.to_excel(writer, index=False, sheet_name='Professors')

    # Get the workbook and worksheet
    workbook = writer.book
    worksheet = writer.sheets['Professors']

    # Adjust column widths
    worksheet.column_dimensions['A'].width = 35  # Professor Name
    worksheet.column_dimensions['B'].width = 60  # Position
    worksheet.column_dimensions['C'].width = 35  # Email
    worksheet.column_dimensions['D'].width = 80  # Keywords
    worksheet.column_dimensions['E'].width = 80  # Data Link

    # Make header bold
    from openpyxl.styles import Font, Alignment
    for cell in worksheet[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal='center', vertical='center')

print(f"Excel file created successfully: {excel_file}")
print(f"Total professors: {len(professors_data)}")
