#!/usr/bin/env python3
"""
BJTU Economics Faculty - Targeted Scraper
Only scrapes known working URLs from School of Economics and Management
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

logging.basicConfig(level=logging.INFO, format='%(message)s')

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
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers, timeout=20, verify=False)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        return response.text
    except:
        return None

def matches_keywords(text):
    if not text:
        return False, []
    text_lower = text.lower()
    matched = [kw for kw in KEYWORDS if kw in text_lower]
    return len(matched) > 0, matched

def extract_email(text):
    if not text:
        return None
    emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
    return ', '.join(emails) if emails else None

# Manually curated list of working URLs from WebFetch results
FACULTY_URLS = [
    ("XU Shoubo", "http://en.sem.bjtu.edu.cn/faculty/ft/9276.htm"),
    ("GOU Juanqiong", "http://en.sem.bjtu.edu.cn/faculty/ft/9243.htm"),
    ("HUANG Zongyuan", "http://en.sem.bjtu.edu.cn/faculty/ft/9175.htm"),
    ("LI Menggang", "http://en.sem.bjtu.edu.cn/faculty/ft/9194.htm"),
    ("LI Xuemei", "http://en.sem.bjtu.edu.cn/faculty/ft/9205.htm"),
    ("MU Dong", "http://en.sem.bjtu.edu.cn/faculty/ft/9261.htm"),
    ("ZHOU Yaodong", "http://en.sem.bjtu.edu.cn/faculty/ft/9210.htm"),
]

# Additional URLs to try (from the pattern)
base_url = "http://en.sem.bjtu.edu.cn/faculty/ft/"
additional_ids = list(range(9100, 9320))  # Range of possible IDs

def main():
    print("="*80)
    print("SCRAPING BJTU SCHOOL OF ECONOMICS AND MANAGEMENT")
    print("="*80)

    professors = []
    checked = 0
    found = 0

    # First, scrape the known faculty
    for name, url in FACULTY_URLS:
        checked += 1
        print(f"[{checked}] Checking: {name}")

        html = get_page(url)
        if not html:
            print(f"  ✗ Could not fetch page")
            continue

        matches, matched_keywords = matches_keywords(html)
        if not matches:
            print(f"  ✗ No keyword match")
            continue

        soup = BeautifulSoup(html, 'html.parser')
        page_text = soup.get_text(separator=' ', strip=True)
        email = extract_email(page_text)

        # Try to get better name from page
        title_tag = soup.find('title')
        if title_tag:
            title_text = title_tag.get_text()
            if '-' in title_text:
                page_name = title_text.split('-')[0].strip()
                if page_name and len(page_name) < 50:
                    name = page_name

        professors.append({
            'Name': name,
            'Title': '',
            'Email': email,
            'Research Areas': '',
            'Profile URL': url,
            'University': 'Beijing Jiaotong University',
            'Country': 'China',
            'Keywords Matched': ', '.join(matched_keywords[:10])
        })

        found += 1
        print(f"  ✓ Match! Keywords: {', '.join(matched_keywords[:5])}")
        time.sleep(0.3)

    # Try additional URLs (sample only to avoid too many requests)
    print(f"\nSearching for additional faculty profiles...")
    for num in range(9100, 9200, 5):  # Sample every 5th ID
        url = f"{base_url}{num}.htm"
        checked += 1

        html = get_page(url)
        if not html:
            continue

        matches, matched_keywords = matches_keywords(html)
        if not matches:
            continue

        soup = BeautifulSoup(html, 'html.parser')
        page_text = soup.get_text(separator=' ', strip=True)

        # Get name from title
        name = "Unknown"
        title_tag = soup.find('title')
        if title_tag:
            title_text = title_tag.get_text()
            if '-' in title_text:
                name = title_text.split('-')[0].strip()

        email = extract_email(page_text)

        professors.append({
            'Name': name,
            'Title': '',
            'Email': email,
            'Research Areas': '',
            'Profile URL': url,
            'University': 'Beijing Jiaotong University',
            'Country': 'China',
            'Keywords Matched': ', '.join(matched_keywords[:10])
        })

        found += 1
        print(f"  ✓ Found: {name}")
        time.sleep(0.3)

    print(f"\nChecked {checked} profiles, found {found} matches")

    if professors:
        df = pd.DataFrame(professors)
        df = df.drop_duplicates(subset=['Name', 'University'], keep='first')

        output_file = 'BJTU_ECONOMICS_FACULTY.xlsx'
        df.to_excel(output_file, index=False, engine='openpyxl')

        print(f"\n{'='*80}")
        print(f"✓ COMPLETED!")
        print(f"{'='*80}")
        print(f"Total professors: {len(df)}")
        print(f"Output file: {output_file}")

        if len(df) > 0:
            print(f"\n{'='*80}")
            print("PROFESSORS FOUND:")
            print(f"{'='*80}")
            print(df[['Name', 'Keywords Matched']].to_string(index=False))

        # Merge with Tsinghua data
        try:
            tsinghua_df = pd.read_excel('FINAL_PROFESSORS_ECONOMICS_ENERGY_ENVIRONMENT.xlsx')
            combined_df = pd.concat([tsinghua_df, df], ignore_index=True)
            combined_df = combined_df.sort_values(['University', 'Name'])

            combined_file = 'TSINGHUA_BJTU_COMBINED_PROFESSORS.xlsx'
            combined_df.to_excel(combined_file, index=False, engine='openpyxl')

            print(f"\n✓ Combined file: {combined_file}")
            print(f"Total: {len(combined_df)} professors")
            print(f"\nBy University:")
            print(combined_df['University'].value_counts().to_string())

        except:
            pass

    else:
        print("\nNo professors found")

if __name__ == "__main__":
    main()
