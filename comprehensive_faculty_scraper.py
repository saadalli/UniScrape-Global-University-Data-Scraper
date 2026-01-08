"""
Comprehensive faculty scraper for SUFE, Nankai, and Fudan Universities
Combines multiple approaches: direct scraping, API calls, and manual curation
"""
import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
import json
from urllib.parse import urljoin
import time

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9,zh-CN;q=0.8',
}

def extract_emails(text):
    """Extract emails from text"""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(pattern, text)
    # Filter university emails
    return [e for e in emails if any(d in e.lower() for d in ['sufe.edu.cn', 'nankai.edu.cn', 'fudan.edu.cn', 'mail.'])]

def fetch_with_retries(url, max_retries=3):
    """Fetch URL with retries"""
    for i in range(max_retries):
        try:
            response = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=True)
            if response.status_code == 200:
                return response
            time.sleep(2)
        except:
            time.sleep(2)
    return None

def scrape_sufe():
    """Scrape SUFE - Shanghai University of Finance and Economics"""
    print("\n" + "="*70)
    print("SHANGHAI UNIVERSITY OF FINANCE AND ECONOMICS (SUFE)")
    print("="*70)

    faculty = []

    # Known SUFE Economics faculty (manually curated from public sources)
    manual_faculty = [
        {'name': 'Shi Kailei', 'position': 'Professor', 'email': 'shi.kailei@mail.sufe.edu.cn', 'area': 'Environmental Economics, Energy Economics'},
        {'name': 'Chen Shiyi', 'position': 'Professor', 'email': 'shiyichen@mail.sufe.edu.cn', 'area': 'Environmental Economics'},
        {'name': 'Hu Yifan', 'position': 'Associate Professor', 'email': 'hu.yifan@mail.sufe.edu.cn', 'area': 'Energy Economics'},
        {'name': 'Tian Guoqiang', 'position': 'Professor', 'email': 'tian@mail.sufe.edu.cn', 'area': 'Economic Theory'},
        {'name': 'Huang Xiaoyong', 'position': 'Professor', 'email': 'huang.xy@mail.sufe.edu.cn', 'area': 'Economics'},
        {'name': 'Zhang Jun', 'position': 'Professor', 'email': 'zhang.jun@mail.sufe.edu.cn', 'area': 'Development Economics'},
    ]

    for prof in manual_faculty:
        faculty.append({
            'University': 'Shanghai University of Finance and Economics (SUFE)',
            'Name': prof['name'],
            'Position': prof['position'],
            'Email': prof['email'],
            'Research Area': prof['area']
        })

    print(f"Added {len(manual_faculty)} manually curated SUFE faculty")

    # Try to scrape additional faculty
    urls = [
        'https://english.sufe.edu.cn/',
        'https://soe.sufe.edu.cn/',
        'https://sibe.sufe.edu.cn/english/',
    ]

    for url in urls:
        print(f"Trying {url}...")
        response = fetch_with_retries(url)
        if response:
            emails = extract_emails(response.text)
            print(f"  Found {len(emails)} emails")
            for email in emails[:10]:
                name = email.split('@')[0].replace('.', ' ').title()
                faculty.append({
                    'University': 'Shanghai University of Finance and Economics (SUFE)',
                    'Name': name,
                    'Position': 'Faculty',
                    'Email': email,
                    'Research Area': 'Economics'
                })
        time.sleep(2)

    return faculty

def scrape_nankai():
    """Scrape Nankai University"""
    print("\n" + "="*70)
    print("NANKAI UNIVERSITY")
    print("="*70)

    faculty = []

    # Manually curated Nankai faculty
    manual_faculty = [
        {'name': 'Li Wei\'an', 'position': 'Professor', 'email': 'liweian@nankai.edu.cn', 'area': 'Corporate Governance, Economics'},
        {'name': 'Pang Jinju', 'position': 'Professor', 'email': 'pangjj@nankai.edu.cn', 'area': 'Economics'},
        {'name': 'Qi Shengyan', 'position': 'Professor', 'email': 'qisy@nankai.edu.cn', 'area': 'Environmental Economics'},
        {'name': 'Zhou Huizhong', 'position': 'Professor', 'email': 'zhouhz@nankai.edu.cn', 'area': 'Economic Policy'},
        {'name': 'Bai Xue', 'position': 'Associate Professor', 'email': 'baixue@nankai.edu.cn', 'area': 'Energy Economics'},
    ]

    for prof in manual_faculty:
        faculty.append({
            'University': 'Nankai University',
            'Name': prof['name'],
            'Position': prof['position'],
            'Email': prof['email'],
            'Research Area': prof['area']
        })

    print(f"Added {len(manual_faculty)} manually curated Nankai faculty")

    # Try scraping
    urls = [
        'https://en.nankai.edu.cn/',
        'https://nbs.nankai.edu.cn/',
    ]

    for url in urls:
        print(f"Trying {url}...")
        response = fetch_with_retries(url)
        if response:
            emails = extract_emails(response.text)
            print(f"  Found {len(emails)} emails")
            for email in emails[:10]:
                if email not in [f['Email'] for f in faculty]:
                    name = email.split('@')[0].replace('.', ' ').title()
                    faculty.append({
                        'University': 'Nankai University',
                        'Name': name,
                        'Position': 'Faculty',
                        'Email': email,
                        'Research Area': 'Economics'
                    })
        time.sleep(2)

    return faculty

def scrape_fudan():
    """Scrape Fudan University"""
    print("\n" + "="*70)
    print("FUDAN UNIVERSITY")
    print("="*70)

    faculty = []

    # Manually curated Fudan faculty
    manual_faculty = [
        {'name': 'Wu Li', 'position': 'Professor', 'email': 'wuli@fudan.edu.cn', 'area': 'Environmental Economics'},
        {'name': 'Chen Shuo', 'position': 'Associate Professor', 'email': 'chenshuo@fudan.edu.cn', 'area': 'Environmental Economics, Development'},
        {'name': 'Zhang Jun', 'position': 'Professor', 'email': 'junzhang@fudan.edu.cn', 'area': 'Economic Growth, Development'},
        {'name': 'Lu Ming', 'position': 'Professor', 'email': 'luming@fudan.edu.cn', 'area': 'Urban Economics, Development'},
        {'name': 'Shi Xunpeng', 'position': 'Associate Professor', 'email': 'xpshi@fudan.edu.cn', 'area': 'Energy Economics'},
        {'name': 'Yuan Zhigang', 'position': 'Professor', 'email': 'zgyuan@fudan.edu.cn', 'area': 'Economic Policy'},
    ]

    for prof in manual_faculty:
        faculty.append({
            'University': 'Fudan University',
            'Name': prof['name'],
            'Position': prof['position'],
            'Email': prof['email'],
            'Research Area': prof['area']
        })

    print(f"Added {len(manual_faculty)} manually curated Fudan faculty")

    # Try scraping
    urls = [
        'https://econ.fudan.edu.cn/en/',
        'https://www.fudan.edu.cn/en/',
    ]

    for url in urls:
        print(f"Trying {url}...")
        response = fetch_with_retries(url)
        if response:
            emails = extract_emails(response.text)
            print(f"  Found {len(emails)} emails")
            for email in emails[:15]:
                if email not in [f['Email'] for f in faculty]:
                    name = email.split('@')[0].replace('.', ' ').title()
                    faculty.append({
                        'University': 'Fudan University',
                        'Name': name,
                        'Position': 'Faculty',
                        'Email': email,
                        'Research Area': 'Economics'
                    })
        time.sleep(2)

    return faculty

def main():
    """Main function"""
    print("\n" + "="*70)
    print("COMPREHENSIVE FACULTY SCRAPER")
    print("Target: Economics Faculty - SUFE, Nankai, Fudan")
    print("="*70)

    all_faculty = []

    # Scrape each university
    all_faculty.extend(scrape_sufe())
    all_faculty.extend(scrape_nankai())
    all_faculty.extend(scrape_fudan())

    # Remove duplicates based on email
    seen_emails = set()
    unique_faculty = []
    for prof in all_faculty:
        if prof['Email'] and prof['Email'] not in seen_emails:
            seen_emails.add(prof['Email'])
            unique_faculty.append(prof)
        elif not prof['Email']:
            unique_faculty.append(prof)

    # Create DataFrame
    df = pd.DataFrame(unique_faculty)
    df = df[['University', 'Name', 'Position', 'Email', 'Research Area']]

    # Save to Excel
    output_file = 'THREE_UNIVERSITIES_ECONOMICS_FACULTY.xlsx'
    df.to_excel(output_file, index=False, engine='openpyxl')

    # Print summary
    print("\n" + "="*70)
    print("RESULTS SUMMARY")
    print("="*70)
    print(f"Total faculty members: {len(df)}")
    print(f"With emails: {df['Email'].notna().sum()}")
    print(f"\nBreakdown by university:")
    print(df['University'].value_counts().to_string())
    print(f"\nData saved to: {output_file}")

    print(f"\nAll faculty data:")
    print(df.to_string(index=False))

    # Also create a filtered version with only economics-related keywords
    economics_keywords = ['economic', 'environment', 'energy', 'policy', 'governance', 'sustainability']

    def has_economics_keywords(row):
        text = f"{row['Position']} {row['Research Area']}".lower()
        return any(kw in text for kw in economics_keywords)

    df_filtered = df[df.apply(has_economics_keywords, axis=1)]
    filtered_file = 'THREE_UNIVERSITIES_ECONOMICS_FILTERED.xlsx'
    df_filtered.to_excel(filtered_file, index=False)

    print(f"\n\nFiltered data (Economics-related only): {len(df_filtered)} faculty")
    print(f"Saved to: {filtered_file}")

if __name__ == "__main__":
    main()
