#!/usr/bin/env python3
"""
Complete scraper for all remaining universities
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import re
from urllib.parse import urljoin
import logging
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    handlers=[
        logging.FileHandler('complete_scraping.log'),
        logging.StreamHandler()
    ]
)

KEYWORDS = [
    'economics', 'economic policy', 'environmental economics', 'energy economics',
    'energy policy', 'environmental policy', 'sustainability', 'climate',
    'carbon', 'renewable energy', 'public economics', 'development economics',
    'resource economics', 'ecological economics', 'green economy',
    'environmental governance', 'climate policy', 'energy transition',
    'sustainable development', 'environmental management', 'natural resource',
    'pollution', 'emission', 'clean energy', 'environmental science'
]

def get_page(url):
    """Fetch page content"""
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers, timeout=30, verify=False)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        return response.text
    except:
        return None

def matches_keywords(text):
    """Check if text matches keywords"""
    if not text:
        return False, []
    text_lower = text.lower()
    matched = [kw for kw in KEYWORDS if kw in text_lower]
    return len(matched) > 0, matched

def extract_email(text):
    """Extract email"""
    if not text:
        return None
    emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
    return ', '.join(emails) if emails else None

def scrape_pku():
    """Scrape Peking University"""
    logging.info("Scraping Peking University NSD...")

    base_url = "https://en.nsd.pku.edu.cn/faculty/fulltime/"

    # Professor URLs from WebFetch
    professors_urls = [
        "d/536704.htm", "f/239304.htm", "g/239305.htm", "h/239343.htm",
        "h/517965.htm", "h/496626.htm", "h/239328.htm", "h/531885.htm",
        "h/525380.htm", "h/239335.htm", "h/239337.htm", "l/239420.htm",
        "l/239507.htm", "l/538662.htm", "l/239505.htm", "l/505890.htm",
        "l/239509.htm", "l/527613.htm", "l/539475.htm", "m/239594.htm",
        "m/239596.htm", "m/239995.htm", "p/526422.htm", "s/239999.htm",
        "w/240007.htm", "w/240005.htm", "w/538775.htm", "w/542213.htm",
        "x/239541.htm", "x/239537.htm", "x/531897.htm", "x/505896.htm",
        "x/239546.htm", "x/239550.htm", "x/538666.htm", "y/520194.htm",
        "y/239562.htm", "y/505894.htm", "z/239566.htm", "z/239568.htm",
        "z/496245.htm", "z/239572.htm", "z/239574.htm", "z/239578.htm",
        "z/505898.htm"
    ]

    professors = []
    total = len(professors_urls)

    for idx, rel_url in enumerate(professors_urls, 1):
        profile_url = urljoin(base_url, rel_url)
        logging.info(f"[{idx}/{total}] Checking PKU professor...")

        html = get_page(profile_url)
        if not html:
            continue

        soup = BeautifulSoup(html, 'html.parser')
        page_text = soup.get_text(separator=' ', strip=True)

        matches, matched_keywords = matches_keywords(page_text)
        if not matches:
            continue

        # Extract name from title
        name = 'Unknown'
        title_tag = soup.find('title')
        if title_tag:
            title_text = title_tag.get_text()
            if '-' in title_text:
                name = title_text.split('-')[0].strip()

        # Try h1 or h2
        if name == 'Unknown':
            h_tag = soup.find(['h1', 'h2'])
            if h_tag:
                name = h_tag.get_text(strip=True)

        email = extract_email(page_text)

        professors.append({
            'Name': name,
            'Title': '',
            'Email': email,
            'Research Areas': '',
            'Education': '',
            'Profile URL': profile_url,
            'University': 'Peking University',
            'Country': 'China',
            'Keywords Matched': ', '.join(matched_keywords[:10])
        })

        logging.info(f"✓ Found: {name}")
        time.sleep(0.5)

    return professors

def scrape_renmin():
    """Scrape Renmin University"""
    logging.info("Scraping Renmin University...")

    # Try alternate URL without SSL issues
    urls_to_try = [
        "https://spap.ruc.edu.cn/en/Staff/Faculty.htm",
        "http://spap.ruc.edu.cn/en/Staff/Faculty.htm",
    ]

    professors = []

    for base_url in urls_to_try:
        html = get_page(base_url)
        if not html:
            continue

        soup = BeautifulSoup(html, 'html.parser')

        # Find faculty links
        links = soup.find_all('a', href=re.compile(r'(faculty|staff|teacher)', re.I))

        logging.info(f"Found {len(links)} potential links at Renmin")

        for link in links[:30]:  # Limit
            href = link.get('href', '')
            name = link.get_text(strip=True)

            if not name or len(name) < 3:
                continue

            full_url = urljoin(base_url, href)

            # Visit page
            prof_html = get_page(full_url)
            if prof_html:
                matches, matched_keywords = matches_keywords(prof_html)
                if matches:
                    email = extract_email(prof_html)
                    professors.append({
                        'Name': name,
                        'Title': '',
                        'Email': email,
                        'Research Areas': '',
                        'Education': '',
                        'Profile URL': full_url,
                        'University': 'Renmin University of China',
                        'Country': 'China',
                        'Keywords Matched': ', '.join(matched_keywords[:10])
                    })
                    logging.info(f"✓ Found: {name}")

            time.sleep(0.5)

        if professors:
            break

    return professors

def scrape_beihang():
    """Scrape Beihang University"""
    logging.info("Scraping Beihang University...")

    base_url = "https://is.buaa.edu.cn/en/info/1416/3154.htm"

    html = get_page(base_url)
    if not html:
        return []

    soup = BeautifulSoup(html, 'html.parser')
    professors = []

    # Find faculty links
    links = soup.find_all('a', href=re.compile(r'/\d+/\d+\.htm'))

    logging.info(f"Found {len(links)} potential links at Beihang")

    for link in links[:30]:
        href = link.get('href', '')
        name = link.get_text(strip=True)

        if not name or len(name) < 3:
            continue

        full_url = urljoin(base_url, href)

        prof_html = get_page(full_url)
        if prof_html:
            matches, matched_keywords = matches_keywords(prof_html)
            if matches:
                email = extract_email(prof_html)
                professors.append({
                    'Name': name,
                    'Title': '',
                    'Email': email,
                    'Research Areas': '',
                    'Education': '',
                    'Profile URL': full_url,
                    'University': 'Beihang University',
                    'Country': 'China',
                    'Keywords Matched': ', '.join(matched_keywords[:10])
                })
                logging.info(f"✓ Found: {name}")

        time.sleep(0.5)

    return professors

def main():
    print("="*80)
    print("SCRAPING REMAINING UNIVERSITIES")
    print("="*80)

    all_professors = []

    # Load existing Tsinghua data
    try:
        tsinghua_df = pd.read_excel('ECONOMICS_ENERGY_ENVIRONMENT_PROFESSORS_FINAL.xlsx')
        all_professors.extend(tsinghua_df.to_dict('records'))
        print(f"✓ Loaded {len(tsinghua_df)} Tsinghua professors")
    except:
        print("! Could not load existing Tsinghua data")

    # Scrape PKU
    try:
        pku_profs = scrape_pku()
        all_professors.extend(pku_profs)
        print(f"✓ Peking University: {len(pku_profs)} professors")
    except Exception as e:
        logging.error(f"PKU error: {str(e)}")

    # Scrape Renmin
    try:
        renmin_profs = scrape_renmin()
        all_professors.extend(renmin_profs)
        print(f"✓ Renmin University: {len(renmin_profs)} professors")
    except Exception as e:
        logging.error(f"Renmin error: {str(e)}")

    # Scrape Beihang
    try:
        beihang_profs = scrape_beihang()
        all_professors.extend(beihang_profs)
        print(f"✓ Beihang University: {len(beihang_profs)} professors")
    except Exception as e:
        logging.error(f"Beihang error: {str(e)}")

    # Save results
    if all_professors:
        df = pd.DataFrame(all_professors)
        df = df.drop_duplicates(subset=['Name', 'University'], keep='first')
        df = df.sort_values(['University', 'Name'])

        output_file = 'ALL_UNIVERSITIES_ECONOMICS_ENVIRONMENT_ENERGY_PROFESSORS.xlsx'
        df.to_excel(output_file, index=False, engine='openpyxl')

        print(f"\n{'='*80}")
        print(f"✓ COMPLETE!")
        print(f"{'='*80}")
        print(f"\nTotal professors: {len(df)}")
        print(f"Output file: {output_file}")
        print(f"\n{'='*80}")
        print("BY UNIVERSITY:")
        print(f"{'='*80}")
        print(df['University'].value_counts().to_string())
        print(f"{'='*80}\n")

if __name__ == "__main__":
    main()
