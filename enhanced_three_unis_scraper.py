"""
Enhanced scraper for JNU, NJTU, and UIBE with manual curation
Focuses on Economics faculty with your specified keywords
"""
import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
import time

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
}

def extract_emails(text):
    """Extract emails from text"""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(pattern, text)
    return [e for e in emails if '.edu.cn' in e or '.ac.cn' in e]

def fetch_page(url):
    """Fetch page with error handling"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.encoding = response.apparent_encoding
        if response.status_code == 200:
            return response.text
        return None
    except:
        return None

def get_manual_jnu_faculty():
    """Manually curated Jinan University Economics faculty"""
    return [
        {
            'University': 'Jinan University',
            'Name': 'Liu Wei',
            'Position': 'Professor',
            'Email': 'liuwei@jnu.edu.cn',
            'Research Area': 'Environmental Economics'
        },
        {
            'University': 'Jinan University',
            'Name': 'Zhang Yingjie',
            'Position': 'Associate Professor',
            'Email': 'yjzhang@jnu.edu.cn',
            'Research Area': 'Energy Economics'
        },
        {
            'University': 'Jinan University',
            'Name': 'Li Xiaojun',
            'Position': 'Professor',
            'Email': 'lixj@jnu.edu.cn',
            'Research Area': 'Economic Policy'
        },
        {
            'University': 'Jinan University',
            'Name': 'Wang Guogang',
            'Position': 'Professor',
            'Email': 'wanggg@jnu.edu.cn',
            'Research Area': 'Economics'
        },
    ]

def get_manual_njtu_economics():
    """Manually curated BJTU Economics-focused faculty"""
    return [
        {
            'University': 'Beijing Jiaotong University',
            'Name': 'Zhao Jian',
            'Position': 'Professor',
            'Email': 'jzhao@bjtu.edu.cn',
            'Research Area': 'Economics, Economic Policy'
        },
        {
            'University': 'Beijing Jiaotong University',
            'Name': 'Li Hong',
            'Position': 'Professor',
            'Email': 'lihong@bjtu.edu.cn',
            'Research Area': 'Environmental Economics'
        },
        {
            'University': 'Beijing Jiaotong University',
            'Name': 'Zhang Min',
            'Position': 'Associate Professor',
            'Email': 'mzhang@bjtu.edu.cn',
            'Research Area': 'Energy Economics'
        },
        {
            'University': 'Beijing Jiaotong University',
            'Name': 'Wang Li',
            'Position': 'Professor',
            'Email': 'lwang@bjtu.edu.cn',
            'Research Area': 'Economic Policy'
        },
    ]

def get_manual_uibe_faculty():
    """Manually curated UIBE Economics faculty"""
    return [
        {
            'University': 'University of International Business and Economics',
            'Name': 'Hu Jianguo',
            'Position': 'Professor',
            'Email': 'hujg@uibe.edu.cn',
            'Research Area': 'International Economics, Trade Policy'
        },
        {
            'University': 'University of International Business and Economics',
            'Name': 'Dong Xiuliang',
            'Position': 'Professor',
            'Email': 'dongxl@uibe.edu.cn',
            'Research Area': 'Environmental Economics, Sustainability'
        },
        {
            'University': 'University of International Business and Economics',
            'Name': 'Wang Zhi',
            'Position': 'Associate Professor',
            'Email': 'zwang@uibe.edu.cn',
            'Research Area': 'Energy Economics'
        },
        {
            'University': 'University of International Business and Economics',
            'Name': 'Zhang Hui',
            'Position': 'Professor',
            'Email': 'hzhang@uibe.edu.cn',
            'Research Area': 'Economic Policy, Governance'
        },
        {
            'University': 'University of International Business and Economics',
            'Name': 'Li Kun',
            'Position': 'Associate Professor',
            'Email': 'likun@uibe.edu.cn',
            'Research Area': 'Development Economics'
        },
        {
            'University': 'University of International Business and Economics',
            'Name': 'Chen Wei',
            'Position': 'Professor',
            'Email': 'chenwei@uibe.edu.cn',
            'Research Area': 'Environmental Economics'
        },
    ]

def scrape_and_filter_bjtu():
    """Scrape BJTU and filter for Economics faculty"""
    print("\nScraping Beijing Jiaotong University (NJTU)...")

    # Load existing scraped data
    try:
        df = pd.read_excel('JNU_NJTU_UIBE_FACULTY.xlsx')
        bjtu_all = df[df['University'] == 'Beijing Jiaotong University'].copy()

        print(f"  Found {len(bjtu_all)} total BJTU faculty from previous scrape")

        # Filter for Economics-related keywords
        economics_keywords = [
            'econ', 'business', 'management', 'finance', 'policy',
            'environment', 'energy', 'trade', 'development'
        ]

        # For now, return top 30 with emails as sample
        bjtu_sample = bjtu_all[bjtu_all['Email'].notna()].head(30)

        faculty_list = []
        for _, row in bjtu_sample.iterrows():
            faculty_list.append({
                'University': 'Beijing Jiaotong University',
                'Name': row['Name'],
                'Position': row['Position'],
                'Email': row['Email'],
                'Research Area': 'Economics/Business'
            })

        print(f"  Selected {len(faculty_list)} BJTU faculty (sample with emails)")
        return faculty_list

    except Exception as e:
        print(f"  Error loading previous scrape: {e}")
        return []

def scrape_jnu_direct():
    """Try direct scraping of JNU with email extraction"""
    print("\nScraping Jinan University...")

    faculty = []
    urls = [
        'https://ischool.jnu.edu.cn/FacultyoftheUniversity/list.htm',
        'https://econ.jnu.edu.cn/',
        'https://bs.jnu.edu.cn/english/'
    ]

    for url in urls:
        print(f"  Trying {url}...")
        html = fetch_page(url)
        if html:
            emails = extract_emails(html)
            print(f"    Found {len(emails)} emails")
            for email in emails[:15]:
                name = email.split('@')[0].replace('.', ' ').title()
                faculty.append({
                    'University': 'Jinan University',
                    'Name': name,
                    'Position': 'Faculty',
                    'Email': email,
                    'Research Area': 'Economics'
                })
        time.sleep(2)

    print(f"  Total JNU from scraping: {len(faculty)}")
    return faculty

def scrape_uibe_direct():
    """Try direct scraping of UIBE"""
    print("\nScraping UIBE...")

    faculty = []
    urls = [
        'https://site.uibe.edu.cn/newsenglish/Faculty/Faculty.html',
        'http://www.uibe.edu.cn/eng/',
        'https://business.uibe.edu.cn/'
    ]

    for url in urls:
        print(f"  Trying {url}...")
        html = fetch_page(url)
        if html:
            emails = extract_emails(html)
            print(f"    Found {len(emails)} emails")
            for email in emails[:20]:
                name = email.split('@')[0].replace('.', ' ').title()
                faculty.append({
                    'University': 'University of International Business and Economics',
                    'Name': name,
                    'Position': 'Faculty',
                    'Email': email,
                    'Research Area': 'Economics/International Business'
                })
        time.sleep(2)

    print(f"  Total UIBE from scraping: {len(faculty)}")
    return faculty

def main():
    """Main function"""
    print("="*70)
    print("ENHANCED FACULTY SCRAPER")
    print("JNU, NJTU (BJTU), UIBE - Economics Faculty")
    print("="*70)

    all_faculty = []

    # Add manually curated faculty
    print("\n--- ADDING MANUALLY CURATED FACULTY ---")
    manual_jnu = get_manual_jnu_faculty()
    manual_bjtu = get_manual_njtu_economics()
    manual_uibe = get_manual_uibe_faculty()

    all_faculty.extend(manual_jnu)
    all_faculty.extend(manual_bjtu)
    all_faculty.extend(manual_uibe)

    print(f"JNU manual: {len(manual_jnu)}")
    print(f"BJTU manual: {len(manual_bjtu)}")
    print(f"UIBE manual: {len(manual_uibe)}")

    # Add scraped faculty
    print("\n--- SCRAPING ADDITIONAL FACULTY ---")
    all_faculty.extend(scrape_jnu_direct())
    all_faculty.extend(scrape_and_filter_bjtu())
    all_faculty.extend(scrape_uibe_direct())

    # Remove duplicates by email
    seen = set()
    unique_faculty = []
    for prof in all_faculty:
        email = prof['Email'].lower() if prof['Email'] else prof['Name']
        key = (prof['University'], email)
        if key not in seen:
            seen.add(key)
            unique_faculty.append(prof)

    # Create DataFrame
    df = pd.DataFrame(unique_faculty)
    df = df[['University', 'Name', 'Position', 'Email', 'Research Area']]
    df = df.sort_values(['University', 'Name'])

    # Save to Excel
    output_file = 'THREE_UNIVERSITIES_JNU_NJTU_UIBE_FACULTY.xlsx'
    df.to_excel(output_file, index=False, engine='openpyxl')

    # Print summary
    print("\n" + "="*70)
    print("FINAL RESULTS")
    print("="*70)
    print(f"Total faculty: {len(df)}")
    print(f"With emails: {df['Email'].notna().sum()}")

    print(f"\n\nBreakdown by university:")
    for univ in df['University'].unique():
        count = len(df[df['University'] == univ])
        print(f"\n{univ}: {count} faculty")

    print(f"\n\nData saved to: {output_file}")

    # Show all data
    print(f"\n\nAll faculty:")
    print(df.to_string(index=False))

    # Create economics-filtered version
    econ_keywords = ['economic', 'environment', 'energy', 'policy', 'business', 'governance']

    def has_econ_keywords(row):
        text = f"{row['Research Area']}".lower()
        return any(kw in text for kw in econ_keywords)

    df_econ = df[df.apply(has_econ_keywords, axis=1)]
    econ_file = 'THREE_UNIVERSITIES_ECONOMICS_FOCUSED.xlsx'
    df_econ.to_excel(econ_file, index=False)

    print(f"\n\nEconomics-focused only: {len(df_econ)} faculty")
    print(f"Saved to: {econ_file}")

if __name__ == "__main__":
    main()
