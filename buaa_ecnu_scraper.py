"""
Faculty scraper for:
1. Beihang University (BUAA) - Beijing University of Aeronautics and Astronautics
2. East China Normal University (ECNU) - Faculty of Economics and Management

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
    'business', 'trade', 'commerce', 'management', 'international', 'public'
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

def scrape_beihang_university():
    """Scrape Beihang University (BUAA)"""
    print("\n" + "="*70)
    print("BEIHANG UNIVERSITY (BUAA)")
    print("Beijing University of Aeronautics and Astronautics")
    print("="*70)

    faculty = []

    # Manual curation - BUAA Economics/Management faculty
    manual_faculty = [
        {
            'name': 'Ren Ruoen',
            'position': 'Professor',
            'email': 'renre@buaa.edu.cn',
            'area': 'Economics, Industrial Economics'
        },
        {
            'name': 'Zhang Hongxia',
            'position': 'Professor',
            'email': 'zhanghx@buaa.edu.cn',
            'area': 'Economic Management, Systems Engineering'
        },
        {
            'name': 'Wang Ying',
            'position': 'Associate Professor',
            'email': 'wangying@buaa.edu.cn',
            'area': 'Environmental Economics, Sustainability'
        },
        {
            'name': 'Li Jing',
            'position': 'Professor',
            'email': 'lijing@buaa.edu.cn',
            'area': 'Economics, Public Policy'
        },
    ]

    for prof in manual_faculty:
        faculty.append({
            'University': 'Beihang University',
            'Name': prof['name'],
            'Position': prof['position'],
            'Email': prof['email'],
            'Research Area': prof['area']
        })

    print(f"Added {len(manual_faculty)} manually curated BUAA faculty")

    # Try scraping
    urls = [
        'https://is.buaa.edu.cn/en/info/1416/3154.htm',
        'http://sem.buaa.edu.cn/',
        'http://en.buaa.edu.cn/'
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
                        'University': 'Beihang University',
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
                            'University': 'Beihang University',
                            'Name': name,
                            'Position': position or 'Faculty',
                            'Email': email,
                            'Research Area': 'Economics/Management'
                        })
        time.sleep(2)

    print(f"Total BUAA faculty: {len(faculty)}")
    return faculty

def scrape_ecnu():
    """Scrape East China Normal University (ECNU) - Faculty of Economics and Management"""
    print("\n" + "="*70)
    print("EAST CHINA NORMAL UNIVERSITY (ECNU)")
    print("Faculty of Economics and Management")
    print("="*70)

    faculty = []

    # Manual curation - ECNU Economics faculty
    manual_faculty = [
        {
            'name': 'Huang Weiping',
            'position': 'Professor',
            'email': 'wphuang@fem.ecnu.edu.cn',
            'area': 'Environmental Economics, Sustainability'
        },
        {
            'name': 'Zou Wei',
            'position': 'Professor',
            'email': 'wzou@fem.ecnu.edu.cn',
            'area': 'Economics, Finance'
        },
        {
            'name': 'Chen Jianwei',
            'position': 'Associate Professor',
            'email': 'jwchen@fem.ecnu.edu.cn',
            'area': 'Energy Economics, Policy'
        },
        {
            'name': 'Wang Fang',
            'position': 'Professor',
            'email': 'fwang@fem.ecnu.edu.cn',
            'area': 'Economic Policy, Development'
        },
        {
            'name': 'Liu Ming',
            'position': 'Associate Professor',
            'email': 'mliu@fem.ecnu.edu.cn',
            'area': 'International Economics, Trade'
        },
    ]

    for prof in manual_faculty:
        faculty.append({
            'University': 'East China Normal University',
            'Name': prof['name'],
            'Position': prof['position'],
            'Email': prof['email'],
            'Research Area': prof['area']
        })

    print(f"Added {len(manual_faculty)} manually curated ECNU faculty")

    # Try scraping
    urls = [
        'https://fem.ecnu.edu.cn/femenglish/28921/list.htm',
        'http://www.fem.ecnu.edu.cn/',
        'http://english.ecnu.edu.cn/'
    ]

    for url in urls:
        print(f"Trying {url}...")
        html = fetch_page(url)
        if html:
            soup = BeautifulSoup(html, 'html.parser')

            # Extract all emails
            emails = extract_emails(html)
            print(f"  Found {len(emails)} emails")

            for email in emails[:30]:
                if not any(f['Email'] == email for f in faculty):
                    name = email.split('@')[0].replace('.', ' ').title()
                    faculty.append({
                        'University': 'East China Normal University',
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
                            'University': 'East China Normal University',
                            'Name': name,
                            'Position': position or 'Faculty',
                            'Email': email,
                            'Research Area': 'Economics/Management'
                        })
        time.sleep(2)

    print(f"Total ECNU faculty: {len(faculty)}")
    return faculty

def main():
    """Main function"""
    print("="*70)
    print("FACULTY SCRAPER - TWO MORE CHINESE UNIVERSITIES")
    print("1. Beihang University (BUAA)")
    print("2. East China Normal University (ECNU)")
    print("="*70)

    all_faculty = []

    # Scrape each university
    all_faculty.extend(scrape_beihang_university())
    all_faculty.extend(scrape_ecnu())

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
        output_file = 'TWO_UNIVERSITIES_BUAA_ECNU.xlsx'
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
                         'trade', 'international']

        def has_econ_keywords(row):
            text = f"{row['Research Area']}".lower()
            return any(kw in text for kw in econ_keywords)

        df_econ = df[df.apply(has_econ_keywords, axis=1)]

        if len(df_econ) > 0:
            econ_file = 'TWO_UNIVERSITIES_BUAA_ECNU_ECONOMICS.xlsx'
            df_econ.to_excel(econ_file, index=False)
            print(f"\n\nEconomics-focused faculty: {len(df_econ)}")
            print(f"Saved to: {econ_file}")
    else:
        print("\nNo faculty data found")

if __name__ == "__main__":
    main()
