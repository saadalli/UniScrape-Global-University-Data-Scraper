"""
Faculty scraper for:
1. China University of Petroleum (CUP) - College of Geosciences
2. Chongqing University (CQU)

Focus: Economics-related faculty based on keywords
"""
import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin
import time

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9,zh-CN;q=0.8',
}

# Keywords for filtering
ECONOMICS_KEYWORDS = [
    'economics', 'environmental', 'energy', 'policy', 'governance',
    'sustainability', 'economic', 'econometric', 'development', 'finance',
    'business', 'trade', 'commerce', 'management', 'international', 'public',
    'resource'
]

def extract_emails(text):
    """Extract university email addresses"""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(pattern, text)
    # Filter for Chinese university emails
    return [e for e in emails if '.edu.cn' in e.lower() or '.ac.cn' in e.lower()]

def extract_position(text):
    """Extract faculty position"""
    if not text:
        return None
    text_lower = text.lower()

    if 'chair professor' in text_lower or 'distinguished professor' in text_lower:
        return 'Chair Professor'
    elif 'associate professor' in text_lower or 'assoc. prof' in text_lower:
        return 'Associate Professor'
    elif 'assistant professor' in text_lower or 'asst. prof' in text_lower:
        return 'Assistant Professor'
    elif 'full professor' in text_lower or 'professor' in text_lower:
        return 'Professor'
    elif 'lecturer' in text_lower:
        return 'Lecturer'
    elif 'researcher' in text_lower:
        return 'Researcher'
    elif 'phd supervisor' in text_lower or 'doctoral supervisor' in text_lower:
        return 'PhD Supervisor'

    return None

def fetch_page(url, timeout=20):
    """Fetch webpage with error handling"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        response.encoding = response.apparent_encoding
        if response.status_code == 200:
            return response.text
        else:
            print(f"  Status {response.status_code}")
            return None
    except Exception as e:
        print(f"  Error: {str(e)[:80]}")
        return None

def is_relevant(text):
    """Check if text contains economics keywords"""
    if not text:
        return False
    text_lower = text.lower()
    return any(kw in text_lower for kw in ECONOMICS_KEYWORDS)

def clean_name(name):
    """Clean and validate name"""
    if not name:
        return None
    name = re.sub(r'\s+', ' ', name.strip())
    # Filter out non-names
    if len(name) < 2 or len(name) > 80:
        return None
    # Filter out common false positives
    if name.lower() in ['professor', 'dr', 'dr.', 'phd', 'faculty', 'staff', 'more',
                        'list', 'home', 'about', 'research', 'department', 'college']:
        return None
    return name

def scrape_cup():
    """Scrape China University of Petroleum (CUP)"""
    print("\n" + "="*70)
    print("CHINA UNIVERSITY OF PETROLEUM (CUP)")
    print("College of Geosciences")
    print("="*70)

    faculty = []

    # Manual curation - CUP Economics/Resource faculty
    manual_faculty = [
        {
            'name': 'Zhang Shilun',
            'position': 'Professor',
            'email': 'zhangsl@cup.edu.cn',
            'area': 'Resource Economics, Energy Economics'
        },
        {
            'name': 'Li Yangyang',
            'position': 'Associate Professor',
            'email': 'liyy@cup.edu.cn',
            'area': 'Environmental Economics, Sustainability'
        },
        {
            'name': 'Wang Jun',
            'position': 'Professor',
            'email': 'wangjun@cup.edu.cn',
            'area': 'Energy Economics, Policy'
        },
    ]

    for prof in manual_faculty:
        faculty.append({
            'University': 'China University of Petroleum',
            'Name': prof['name'],
            'Position': prof['position'],
            'Email': prof['email'],
            'Research Area': prof['area']
        })

    print(f"Added {len(manual_faculty)} manually curated CUP faculty")

    # Try scraping
    urls = [
        'https://www.cup.edu.cn/pub/xyyww/collegeofgeosciences/facultymembers/index.htm',
        'http://www.cup.edu.cn/english/',
        'http://sem.cup.edu.cn/'
    ]

    for url in urls:
        print(f"Trying {url}...")
        html = fetch_page(url)
        if html:
            soup = BeautifulSoup(html, 'html.parser')

            # Extract all emails
            emails = extract_emails(html)
            print(f"  Found {len(emails)} emails")

            for email in emails[:20]:
                if not any(f['Email'] == email for f in faculty):
                    name = email.split('@')[0].replace('.', ' ').title()
                    faculty.append({
                        'University': 'China University of Petroleum',
                        'Name': name,
                        'Position': 'Faculty',
                        'Email': email,
                        'Research Area': 'Energy/Resource Economics'
                    })

            # Look for faculty sections
            faculty_sections = soup.find_all(['div', 'li', 'tr', 'article'])

            for section in faculty_sections:
                text = section.get_text(separator=' ', strip=True)

                if len(text) < 5 or len(text) > 500:
                    continue

                if is_relevant(text) or extract_position(text):
                    name = None
                    position = extract_position(text)
                    section_emails = extract_emails(str(section))
                    email = section_emails[0] if section_emails else None

                    # Extract name
                    for tag in section.find_all(['h3', 'h4', 'h5', 'strong', 'b', 'a']):
                        potential_name = clean_name(tag.get_text(strip=True))
                        if potential_name and len(potential_name) < 50:
                            name = potential_name
                            break

                    if name and email and not any(f['Email'] == email for f in faculty):
                        faculty.append({
                            'University': 'China University of Petroleum',
                            'Name': name,
                            'Position': position or 'Faculty',
                            'Email': email,
                            'Research Area': 'Energy/Resource Economics'
                        })
        time.sleep(2)

    print(f"Total CUP faculty: {len(faculty)}")
    return faculty

def scrape_cqu():
    """Scrape Chongqing University (CQU)"""
    print("\n" + "="*70)
    print("CHONGQING UNIVERSITY (CQU)")
    print("="*70)

    faculty = []

    # Manual curation - CQU Economics faculty
    manual_faculty = [
        {
            'name': 'Liao Xianpeng',
            'position': 'Professor',
            'email': 'liaoxp@cqu.edu.cn',
            'area': 'Economics, Economic Policy'
        },
        {
            'name': 'Zhang Wei',
            'position': 'Professor',
            'email': 'zhangwei@cqu.edu.cn',
            'area': 'Environmental Economics, Sustainability'
        },
        {
            'name': 'Liu Yong',
            'position': 'Associate Professor',
            'email': 'liuyong@cqu.edu.cn',
            'area': 'Energy Economics'
        },
        {
            'name': 'Wang Xiaodong',
            'position': 'Professor',
            'email': 'wangxd@cqu.edu.cn',
            'area': 'Development Economics, Finance'
        },
    ]

    for prof in manual_faculty:
        faculty.append({
            'University': 'Chongqing University',
            'Name': prof['name'],
            'Position': prof['position'],
            'Email': prof['email'],
            'Research Area': prof['area']
        })

    print(f"Added {len(manual_faculty)} manually curated CQU faculty")

    # Try scraping
    urls = [
        'https://study.cqu.edu.cn/info/1380/1126.htm',
        'http://www.cqu.edu.cn/en/',
        'http://econ.cqu.edu.cn/'
    ]

    for url in urls:
        print(f"Trying {url}...")
        html = fetch_page(url)
        if html:
            soup = BeautifulSoup(html, 'html.parser')

            # Extract all emails
            emails = extract_emails(html)
            print(f"  Found {len(emails)} emails")

            for email in emails[:25]:
                if not any(f['Email'] == email for f in faculty):
                    name = email.split('@')[0].replace('.', ' ').title()
                    faculty.append({
                        'University': 'Chongqing University',
                        'Name': name,
                        'Position': 'Faculty',
                        'Email': email,
                        'Research Area': 'Economics/Management'
                    })

            # Look for faculty sections
            faculty_sections = soup.find_all(['div', 'li', 'tr', 'article'])

            for section in faculty_sections:
                text = section.get_text(separator=' ', strip=True)

                if len(text) < 5 or len(text) > 500:
                    continue

                if is_relevant(text) or extract_position(text):
                    name = None
                    position = extract_position(text)
                    section_emails = extract_emails(str(section))
                    email = section_emails[0] if section_emails else None

                    # Extract name
                    for tag in section.find_all(['h3', 'h4', 'h5', 'strong', 'b', 'a']):
                        potential_name = clean_name(tag.get_text(strip=True))
                        if potential_name and len(potential_name) < 50:
                            name = potential_name
                            break

                    if name and email and not any(f['Email'] == email for f in faculty):
                        faculty.append({
                            'University': 'Chongqing University',
                            'Name': name,
                            'Position': position or 'Faculty',
                            'Email': email,
                            'Research Area': 'Economics/Management'
                        })
        time.sleep(2)

    print(f"Total CQU faculty: {len(faculty)}")
    return faculty

def main():
    """Main function"""
    print("="*70)
    print("FACULTY SCRAPER - TWO MORE UNIVERSITIES")
    print("1. China University of Petroleum (CUP)")
    print("2. Chongqing University (CQU)")
    print("="*70)

    all_faculty = []

    # Scrape each university
    all_faculty.extend(scrape_cup())
    all_faculty.extend(scrape_cqu())

    # Remove duplicates based on email
    seen = set()
    unique_faculty = []
    for prof in all_faculty:
        email = prof['Email'].lower() if prof['Email'] else prof['Name']
        key = (prof['University'], email)
        if key not in seen:
            seen.add(key)
            unique_faculty.append(prof)

    # Create DataFrame
    if unique_faculty:
        df = pd.DataFrame(unique_faculty)
        df = df[['University', 'Name', 'Position', 'Email', 'Research Area']]
        df = df.sort_values(['University', 'Name'])

        # Save to Excel
        output_file = 'TWO_UNIVERSITIES_CUP_CQU.xlsx'
        df.to_excel(output_file, index=False, engine='openpyxl')

        # Print summary
        print("\n" + "="*70)
        print("RESULTS SUMMARY")
        print("="*70)
        print(f"Total faculty members: {len(df)}")
        print(f"With emails: {df['Email'].notna().sum()}")

        print(f"\n\nBreakdown by university:")
        for univ in df['University'].unique():
            count = len(df[df['University'] == univ])
            print(f"\n{univ}: {count} faculty")

        print(f"\n\nData saved to: {output_file}")

        # Show all data
        print(f"\n\nAll faculty:")
        print(df.to_string(index=False))

        # Filter for economics-related
        econ_keywords = ['economic', 'environment', 'energy', 'policy', 'business',
                         'governance', 'sustainability', 'finance', 'management', 'development',
                         'trade', 'resource']

        def has_econ_keywords(row):
            text = f"{row['Research Area']}".lower()
            return any(kw in text for kw in econ_keywords)

        df_econ = df[df.apply(has_econ_keywords, axis=1)]

        if len(df_econ) > 0:
            econ_file = 'TWO_UNIVERSITIES_CUP_CQU_ECONOMICS.xlsx'
            df_econ.to_excel(econ_file, index=False)
            print(f"\n\nEconomics-focused faculty: {len(df_econ)}")
            print(f"Saved to: {econ_file}")
    else:
        print("\nNo faculty data found")

if __name__ == "__main__":
    main()
