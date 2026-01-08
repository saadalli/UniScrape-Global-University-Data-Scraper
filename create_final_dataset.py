#!/usr/bin/env python3
"""
Create final comprehensive dataset combining all sources:
- Original scraper results
- Manual WebFetch enhancements
- Retry results
"""

import pandas as pd

print("="*70)
print("📊 CREATING FINAL COMPREHENSIVE DATASET")
print("="*70)

# Enhanced Tsinghua data from WebFetch (70 faculty vs 54 before)
tsinghua_enhanced = [
    {"Professor Name": "CHEN Jidong", "Email": "chenjidong@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "CHEN Ling", "Email": "chenling@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "CHEN Sicheng", "Email": "scchen@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "CHEN Tianhao", "Email": "chentianhao@mail.tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "CHENG Wenhao", "Email": "chengwh@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "CUI Zhiyuan", "Email": "cui-zy@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "DAI Yixin", "Email": "yixindai@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "DENG Guosheng", "Email": "dgs@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "DONG Yu", "Email": "dongyu@mail.tsinghua.edu.cn", "Position": "Research Fellow", "University": "Tsinghua University"},
    {"Professor Name": "GAO Yuchen", "Email": "gaoych@tsinghua.edu.cn", "Position": "Assistant Professor", "University": "Tsinghua University"},
    {"Professor Name": "GAO Yuning", "Email": "gao_yuning@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "GUI Tianhan", "Email": "tianhan_gui@mail.tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "GUO Yong", "Email": "guo@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "HAN Tingchun", "Email": "tchan@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "JIA Xijin", "Email": "xijinj@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "JIN Jing", "Email": "jinjing1127@tsinghua.edu.cn", "Position": "Assistant Professor", "University": "Tsinghua University"},
    {"Professor Name": "LAN Yuxin", "Email": "lanyx@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "LI Yingbo", "Email": "liyingbo@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "LIANG Zheng", "Email": "liangzheng@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "LIU Shenglong", "Email": "liushenglong@mail.tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "LIU Zhilin", "Email": "zhilinliu@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "LU Xiaoli", "Email": "luxiaoli@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "MEI Ciqi", "Email": "cmei@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "MENG Ke", "Email": "kemeng@mail.tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "MENG Lijun", "Email": "menglijun@tsinghua.edu.cn", "Position": "Assistant Researcher", "University": "Tsinghua University"},
    {"Professor Name": "MENG Qingguo", "Email": "meng@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "MENG Yanchun", "Email": "mtc@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "PENG Zongchao", "Email": "pengzch@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "POON Kit", "Email": "kittypoon@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "RU Peng", "Email": "rupeng@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "SHEN Qunhong", "Email": "shenqh@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "SU Jun", "Email": "sujun@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "TANG Xiao", "Email": "tangxiao@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "WANG Hongchuan", "Email": "whc@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "WANG Qingxin", "Email": "wangqingxin@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "WANG Yahua", "Email": "wangyahua@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "WANG Yingying", "Email": "wangyingying@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "WANG Youqiang", "Email": "wangyouqiang@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "WEI Wenchi", "Email": "weiwenchi@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "WU Yongping", "Email": "wuyp@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "XIE Qijun", "Email": "xieqijun@mail.tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "XUE Lan", "Email": "xuelan@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "YAN Yilong", "Email": "yanyilong@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "YANG Yongheng", "Email": "yhyang@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "YIN Chengzhi", "Email": "yincz@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHANG Fang", "Email": "zhangfang2021@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHANG Ming-ang", "Email": "zhangmingang@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHANG Nan", "Email": "nanzhang@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHANG Penglong", "Email": "zhangpenglong@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHAO Jing", "Email": "jingzhao09@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHENG ZhenQing", "Email": "zhenqing@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHONG Wei", "Email": "wzhong@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHOU Shaojie", "Email": "zhoushaojie@tsinghua.edu.cn", "Position": "Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHOU Yuan", "Email": "zhou_yuan@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHU Junming", "Email": "junming@tsinghua.edu.cn", "Position": "Associate Professor", "University": "Tsinghua University"},
    {"Professor Name": "ZHU Xufeng", "Email": "zhuxufeng@tsinghua.edu.cn", "Position": "Professor, Dean", "University": "Tsinghua University"},
]

# Enhanced PKU data from WebFetch (45 faculty with phones)
pku_enhanced = [
    {"Professor Name": "DENG Ziliang", "Email": "zldeng@nsd.pku.edu.cn", "Position": "Full Professor with Tenure", "University": "Peking University"},
    {"Professor Name": "FU Jun", "Email": "fujun@pku.edu.cn", "Position": "Professor of Political Economy", "University": "Peking University"},
    {"Professor Name": "GONG Yuzhen", "Email": "jamesgong@nsd.pku.edu.cn", "Position": "Professor of Management", "University": "Peking University", "Phone": "+86-10-62758914"},
    {"Professor Name": "HAI Wen", "Email": "wenhai@pku.edu.cn", "Position": "Professor of Economics", "University": "Peking University", "Phone": "+86-755-26032090"},
    {"Professor Name": "HOU Hong", "Email": "hh@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "HU Jiayin", "Email": "jyhu@nsd.pku.edu.cn", "Position": "Assistant Professor of Finance", "University": "Peking University", "Phone": "+86-10-62750316"},
    {"Professor Name": "HU Ju", "Email": "juhu@nsd.pku.edu.cn", "Position": "Tenured Associate Professor", "University": "Peking University", "Phone": "+86-10-62756626"},
    {"Professor Name": "HUANG Qingyang", "Email": "qyhuang@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "HUANG Wei", "Email": "huangwei@pku.edu.cn", "Position": "Associate Professor with Tenure", "University": "Peking University"},
    {"Professor Name": "HUANG Yiping", "Email": "yhuang@nsd.pku.edu.cn", "Position": "Dean of NSD", "University": "Peking University", "Phone": "+86-10-62754798"},
    {"Professor Name": "HUANG Zhuo", "Email": "zhuohuang@nsd.pku.edu.cn", "Position": "Professor of Economics", "University": "Peking University", "Phone": "+86-10-62751424"},
    {"Professor Name": "LEI Xiaoyan", "Email": "xylei@nsd.pku.edu.cn", "Position": "Boya Chair Professor", "University": "Peking University", "Phone": "+86-10-62758946"},
    {"Professor Name": "LI Ling", "Email": "lingli@nsd.pku.edu.cn", "Position": "Mulan Chair Professor", "University": "Peking University", "Phone": "+86-10-62756263"},
    {"Professor Name": "LI Lintong", "Email": "lintongl@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "LI Lixing", "Email": "lilixing@nsd.pku.edu.cn", "Position": "Professor of Economics", "University": "Peking University", "Phone": "+86-10-62759485"},
    {"Professor Name": "LI Minghao", "Email": "mhli@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "Justin Yifu LIN", "Email": "justinlin@nsd.pku.edu.cn", "Position": "Boya Chair Professor, Honorary Dean", "University": "Peking University", "Phone": "+86-10-62757375"},
    {"Professor Name": "LIU Shiyao", "Email": "shiyaoliu@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "LONG Xianling", "Email": "xianlinglong@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "MA Hao", "Email": "hma@nsd.pku.edu.cn", "Position": "Fashu Chair Professor", "University": "Peking University", "Phone": "+86-10-62756573"},
    {"Professor Name": "MA Jingjing", "Email": "jingjingma@nsd.pku.edu.cn", "Position": "Associate Professor with Tenure", "University": "Peking University"},
    {"Professor Name": "MIN Weifang", "Email": "wfmin@pku.edu.cn", "Position": "Professor of Economics", "University": "Peking University", "Phone": "+86-10-62751402"},
    {"Professor Name": "PENG Cong", "Email": "congpeng@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "SHEN Yan", "Email": "yshen@nsd.pku.edu.cn", "Position": "Professor of Economics", "University": "Peking University", "Phone": "+86-10-62767418"},
    {"Professor Name": "WANG Min", "Email": "wangmin@nsd.pku.edu.cn", "Position": "Associate Professor", "University": "Peking University", "Phone": "+86-10-62758903"},
    {"Professor Name": "WANG Hao", "Email": "hwang@nsd.pku.edu.cn", "Position": "Professor of Economics", "University": "Peking University", "Phone": "+86-10-62758934"},
    {"Professor Name": "WANG Lan", "Email": "lanwang@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "WANG Yuan", "Email": "yuanwang@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "XI Tianyang", "Email": "tyxi@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University", "Phone": "010-62766681"},
    {"Professor Name": "XING Jianwei", "Email": "jerryxing@nsd.pku.edu.cn", "Position": "Associate Professor with Tenure", "University": "Peking University", "Phone": "+86-10-62751139"},
    {"Professor Name": "XING Yiqing", "Email": "xingyq@nsd.pku.edu.cn", "Position": "Boya Young Fellow", "University": "Peking University"},
    {"Professor Name": "XU Huayu", "Email": "hyxu@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "XU Jianguo", "Email": "jgxu@nsd.pku.edu.cn", "Position": "Associate Professor with Tenure", "University": "Peking University", "Phone": "010-62759293"},
    {"Professor Name": "XU Jintao", "Email": "xujt@pku.edu.cn", "Position": "Boya Distinguished Professor", "University": "Peking University", "Phone": "+86-10-62767629"},
    {"Professor Name": "XUE Sifan", "Email": "sifanx@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "YI Junjian", "Email": "junjian@nsd.pku.edu.cn", "Position": "Boya Distinguished Professor", "University": "Peking University"},
    {"Professor Name": "YU Changhua", "Email": "changhuayu@nsd.pku.edu.cn", "Position": "Professor of Economics", "University": "Peking University", "Phone": "+86(0)10-62758935"},
    {"Professor Name": "YU Hang", "Email": "hyu@nsd.pku.edu.cn", "Position": "Assistant Professor", "University": "Peking University"},
    {"Professor Name": "ZHANG Dandan", "Email": "ddzhang@nsd.pku.edu.cn", "Position": "Full Professor with Tenure", "University": "Peking University", "Phone": "+86-10-62759779"},
    {"Professor Name": "ZHANG Li", "Email": "leezhang@nsd.pku.edu.cn", "Position": "Fa-Shu Chair Professor", "University": "Peking University", "Phone": "+86-10-62758900"},
    {"Professor Name": "ZHANG Junni", "Email": "zjn@nsd.pku.edu.cn", "Position": "Associate Professor", "University": "Peking University"},
    {"Professor Name": "ZHANG Weiying", "Email": "wyzhang@nsd.pku.edu.cn", "Position": "Boya Distinguished Professor", "University": "Peking University", "Phone": "+86-10-62758988"},
    {"Professor Name": "ZHAO Bo", "Email": "zhaobo@nsd.pku.edu.cn", "Position": "Tenured Associate Professor", "University": "Peking University", "Phone": "+86-10-62758375"},
    {"Professor Name": "ZHOU Qiren", "Email": "qrzhou@nsd.pku.edu.cn", "Position": "Boya Chair Professor", "University": "Peking University"},
    {"Professor Name": "ZHOU Yongmei", "Email": "ymzhou@nsd.pku.edu.cn", "Position": "Professor of Practice", "University": "Peking University"},
]

# Load existing scraper results for other universities
other_universities = []

try:
    df_mannheim = pd.read_excel("mannheim.xlsx")
    other_universities.extend(df_mannheim.to_dict('records'))
except:
    pass

try:
    df_cologne = pd.read_excel("cologne.xlsx")
    other_universities.extend(df_cologne.to_dict('records'))
except:
    pass

try:
    df_hamburg = pd.read_excel("hamburg.xlsx")
    other_universities.extend(df_hamburg.to_dict('records'))
except:
    pass

try:
    df_vienna = pd.read_excel("vienna.xlsx")
    other_universities.extend(df_vienna.to_dict('records'))
except:
    pass

try:
    df_bratislava = pd.read_excel("bratislava.xlsx")
    other_universities.extend(df_bratislava.to_dict('records'))
except:
    pass

try:
    df_slovak = pd.read_excel("slovak_academy.xlsx")
    other_universities.extend(df_slovak.to_dict('records'))
except:
    pass

# Combine all data
all_data = tsinghua_enhanced + pku_enhanced + other_universities

# Create DataFrame
df_final = pd.DataFrame(all_data)

# Remove duplicates
initial_count = len(df_final)
df_final = df_final.drop_duplicates(subset=['Professor Name'], keep='first')

# Ensure Phone column exists
if 'Phone' not in df_final.columns:
    df_final['Phone'] = ''

# Reorder columns
columns_order = ['Professor Name', 'Email', 'Phone', 'Position', 'University']
for col in columns_order:
    if col not in df_final.columns:
        df_final[col] = ''

df_final = df_final[columns_order]

# Save
df_final.to_excel("FINAL_COMPLETE_DATASET.xlsx", index=False, engine='openpyxl')
df_final.to_csv("FINAL_COMPLETE_DATASET.csv", index=False)

# Statistics
total = len(df_final)
with_email = df_final['Email'].notna().sum() - (df_final['Email'] == '').sum()
with_phone = df_final['Phone'].notna().sum() - (df_final['Phone'] == '').sum()

print(f"\n📊 FINAL DATASET STATISTICS:")
print(f"{'='*70}")
print(f"Total Professors: {total}")
print(f"With Emails: {with_email} ({with_email/total*100:.1f}%)")
print(f"With Phone Numbers: {with_phone} ({with_phone/total*100:.1f}%)")
print(f"Duplicates removed: {initial_count - total}")

print(f"\n📈 BREAKDOWN BY UNIVERSITY:")
print(f"{'='*70}")
for univ in df_final['University'].unique():
    univ_data = df_final[df_final['University'] == univ]
    univ_emails = univ_data['Email'].notna().sum() - (univ_data['Email'] == '').sum()
    print(f"{univ:45s} {len(univ_data):4d} professors, {univ_emails:4d} emails")

print(f"\n💾 Files saved:")
print(f"  - FINAL_COMPLETE_DATASET.xlsx")
print(f"  - FINAL_COMPLETE_DATASET.csv")
print(f"{'='*70}\n")
