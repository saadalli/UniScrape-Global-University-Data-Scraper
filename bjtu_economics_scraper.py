#!/usr/bin/env python3
"""
Beijing Jiaotong University - School of Economics and Management Scraper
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
        logging.FileHandler('bjtu_scraping.log'),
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
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    try:
        response = requests.get(url, headers=headers, timeout=30, verify=False)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        return response.text
    except Exception as e:
        logging.error(f"Failed to fetch {url}: {str(e)}")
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

def scrape_bjtu():
    """Scrape Beijing Jiaotong University Economics Faculty"""
    logging.info("Starting BJTU Economics Faculty scraping...")

    base_url = "https://en.bjtu.edu.cn/Faculty/list/tmp/index.htm"

    html = get_page(base_url)
    if not html:
        return []

    soup = BeautifulSoup(html, 'html.parser')
    professors = []

    # Find all links that point to faculty profiles
    # Looking for links with pattern like "http://en.sem.bjtu.edu.cn/faculty/ft/*.htm"
    all_links = soup.find_all('a', href=True)

    faculty_links = []
    for link in all_links:
        href = link.get('href', '')
        # Look for economics/management faculty links
        if 'sem.bjtu.edu.cn' in href or 'faculty' in href.lower():
            full_url = urljoin(base_url, href)
            name = link.get_text(strip=True)
            if name and len(name) > 2:  # Valid name
                faculty_links.append((name, full_url))

    # Also look for table rows with faculty information
    tables = soup.find_all('table')
    for table in tables:
        rows = table.find_all('tr')
        for row in rows:
            cells = row.find_all('td')
            if len(cells) >= 2:
                # First cell usually has name
                name_cell = cells[0]
                name = name_cell.get_text(strip=True)

                # Look for link in the row
                link = row.find('a', href=True)
                if link:
                    href = link.get('href', '')
                    full_url = urljoin(base_url, href)

                    # Check if it's economics/management related
                    row_text = row.get_text().lower()
                    if 'econom' in row_text or 'management' in row_text or 'sem.bjtu' in href:
                        if name and len(name) > 2:
                            faculty_links.append((name, full_url))

    # Remove duplicates
    faculty_links = list(set(faculty_links))

    logging.info(f"Found {len(faculty_links)} potential faculty links")

    # Visit each faculty page
    for idx, (name, profile_url) in enumerate(faculty_links[:100], 1):  # Limit to first 100
        logging.info(f"[{idx}/{min(len(faculty_links), 100)}] Checking: {name}")

        # Get faculty profile page
        prof_html = get_page(profile_url)
        if not prof_html:
            continue

        # Check if matches keywords
        matches, matched_keywords = matches_keywords(prof_html)

        if not matches:
            logging.info(f"  ✗ No keyword match")
            continue

        # Extract additional information
        soup_prof = BeautifulSoup(prof_html, 'html.parser')
        page_text = soup_prof.get_text(separator=' ', strip=True)

        # Get email
        email = extract_email(page_text)

        # Try to get better name from profile page
        profile_name = name
        title_tag = soup_prof.find('title')
        if title_tag:
            title_text = title_tag.get_text()
            if '-' in title_text:
                profile_name = title_text.split('-')[0].strip()

        # Try h1, h2, h3 for name
        if profile_name == name or not profile_name:
            for tag in soup_prof.find_all(['h1', 'h2', 'h3'])[:3]:
                tag_text = tag.get_text(strip=True)
                if tag_text and len(tag_text) < 50 and len(tag_text) > 2:
                    profile_name = tag_text
                    break

        # Extract title/position
        title = ''
        for elem in soup_prof.find_all(['p', 'div', 'span'])[:20]:
            text = elem.get_text()
            if re.search(r'professor|associate|assistant|lecturer|dean', text, re.I):
                if len(text) < 200:
                    title = text.strip()
                    break

        # Extract research areas
        research = ''
        for heading in soup_prof.find_all(['h2', 'h3', 'h4', 'strong', 'b']):
            if re.search(r'research|interest|area', heading.get_text(), re.I):
                next_elem = heading.find_next(['div', 'p', 'ul', 'li'])
                if next_elem:
                    research = next_elem.get_text(separator=', ', strip=True)[:500]
                    break

        professors.append({
            'Name': profile_name,
            'Title': title[:200] if title else '',
            'Email': email,
            'Research Areas': research,
            'Education': '',
            'Profile URL': profile_url,
            'University': 'Beijing Jiaotong University',
            'Country': 'China',
            'Keywords Matched': ', '.join(matched_keywords[:10])
        })

        logging.info(f"  ✓ {profile_name} - Keywords: {', '.join(matched_keywords[:5])}...")
        time.sleep(0.5)

    return professors

def main():
    print("="*80)
    print("SCRAPING BEIJING JIAOTONG UNIVERSITY - ECONOMICS FACULTY")
    print("="*80)

    professors = scrape_bjtu()

    if professors:
        df = pd.DataFrame(professors)
        df = df.drop_duplicates(subset=['Name', 'University'], keep='first')
        df = df.sort_values(['Name'])

        output_file = 'BJTU_ECONOMICS_PROFESSORS.xlsx'
        df.to_excel(output_file, index=False, engine='openpyxl')

        print(f"\n{'='*80}")
        print(f"✓ SCRAPING COMPLETED!")
        print(f"{'='*80}")
        print(f"\nTotal professors found: {len(df)}")
        print(f"Output file: {output_file}")
        print(f"\n{'='*80}")
        print("SAMPLE PROFESSORS:")
        print(f"{'='*80}")
        print(df[['Name', 'Email', 'Keywords Matched']].head(10).to_string(index=False))
        print(f"{'='*80}\n")

        # Merge with existing Tsinghua data
        try:
            tsinghua_df = pd.read_excel('FINAL_PROFESSORS_ECONOMICS_ENERGY_ENVIRONMENT.xlsx')
            combined_df = pd.concat([tsinghua_df, df], ignore_index=True)
            combined_df = combined_df.drop_duplicates(subset=['Name', 'University'], keep='first')
            combined_df = combined_df.sort_values(['University', 'Name'])

            combined_file = 'COMBINED_TSINGHUA_BJTU_PROFESSORS.xlsx'
            combined_df.to_excel(combined_file, index=False, engine='openpyxl')

            print(f"\n✓ Combined file created: {combined_file}")
            print(f"Total professors: {len(combined_df)}")
            print(f"\nBy University:")
            print(combined_df['University'].value_counts().to_string())

        except Exception as e:
            logging.error(f"Could not merge with existing data: {str(e)}")

    else:
        print("No professors found matching the criteria")

if __name__ == "__main__":
    main()
