#!/usr/bin/env python3
"""
ULTRA-COMPREHENSIVE UNIVERSITY SCRAPER
- Recursively crawls ALL pages from each university
- Extracts EVERYTHING: emails, phones, offices, addresses, research areas
- Multiple fallback approaches (requests, Selenium, requests-html)
- Aggressive email extraction from all sources
"""

import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
import time
from urllib.parse import urljoin, urlparse
import warnings
import json
from collections import defaultdict
warnings.filterwarnings('ignore')

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from webdriver_manager.chrome import ChromeDriverManager
    SELENIUM_AVAILABLE = True
except:
    SELENIUM_AVAILABLE = False

try:
    from requests_html import HTMLSession
    REQUESTS_HTML_AVAILABLE = True
except:
    REQUESTS_HTML_AVAILABLE = False


class UltraComprehensiveScraper:
    def __init__(self, max_pages_per_domain=500):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        self.max_pages = max_pages_per_domain
        self.visited_urls = set()
        self.all_data = []

        # Initialize Selenium
        if SELENIUM_AVAILABLE:
            print("🤖 Initializing Selenium WebDriver...")
            chrome_options = Options()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--disable-blink-features=AutomationControlled')
            chrome_options.page_load_strategy = 'normal'

            try:
                self.driver = webdriver.Chrome(
                    service=Service(ChromeDriverManager().install()),
                    options=chrome_options
                )
                self.driver.set_page_load_timeout(30)
                self.driver.implicitly_wait(5)
            except:
                self.driver = None
        else:
            self.driver = None

        # Initialize requests-html session
        if REQUESTS_HTML_AVAILABLE:
            self.html_session = HTMLSession()
        else:
            self.html_session = None

    def extract_all_emails(self, text_or_soup):
        """Extract ALL email addresses using multiple patterns"""
        if isinstance(text_or_soup, str):
            text = text_or_soup
        else:
            # Check for mailto links first
            mailto_links = text_or_soup.find_all('a', href=re.compile(r'mailto:', re.I))
            emails = []
            for link in mailto_links:
                email = link['href'].replace('mailto:', '').split('?')[0].split(';')[0].strip()
                if '@' in email:
                    emails.append(email.lower())
            text = text_or_soup.get_text()

        # Multiple email patterns
        patterns = [
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b',
            r'[A-Za-z0-9._%+-]+\s*\[\s*at\s*\]\s*[A-Za-z0-9.-]+\s*\[\s*dot\s*\]\s*[A-Za-z]{2,7}',
            r'[A-Za-z0-9._%+-]+\s*@\s*[A-Za-z0-9.-]+\s*\.\s*[A-Za-z]{2,7}',
        ]

        for pattern in patterns:
            found = re.findall(pattern, text, re.I)
            for email in found:
                email = email.lower().replace('[at]', '@').replace('[dot]', '.').replace(' ', '')
                if '@' in email and 'example' not in email and '@media' not in email:
                    if email not in emails:
                        emails.append(email)

        return emails

    def extract_phone_numbers(self, text):
        """Extract phone numbers"""
        patterns = [
            r'\+?\d{1,4}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}',
            r'Tel\.?:?\s*\+?\d+[-.\s\d]+',
            r'Phone:?\s*\+?\d+[-.\s\d]+',
        ]

        phones = []
        for pattern in patterns:
            found = re.findall(pattern, text, re.I)
            phones.extend(found)

        return [p.strip() for p in phones if len(p) > 7]

    def extract_office_location(self, text):
        """Extract office/room numbers"""
        patterns = [
            r'(?:Office|Room|Building)\s*:?\s*[A-Z]?-?\d+[A-Z]?\.?\d*',
            r'(?:Büro|Raum)\s*:?\s*[A-Z]?-?\d+[A-Z]?\.?\d*',
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.I)
            if match:
                return match.group(0).strip()
        return ''

    def extract_comprehensive_data(self, soup, url, university_name):
        """Extract ALL available information from a page"""
        results = []

        # Find all potential faculty/staff entries
        # Look for various container patterns
        containers = []

        # Pattern 1: Cards/Boxes
        containers.extend(soup.find_all(['div', 'article', 'section'], class_=re.compile(r'(person|profile|faculty|staff|member|card|team)', re.I)))

        # Pattern 2: List items
        containers.extend(soup.find_all('li'))

        # Pattern 3: Table rows
        containers.extend(soup.find_all('tr'))

        # Pattern 4: Any element containing professor/dr title
        all_elements = soup.find_all(text=re.compile(r'(Prof\.|Dr\.|Professor|PhD|Ph\.D\.)', re.I))
        for elem in all_elements:
            parent = elem.find_parent(['div', 'article', 'section', 'li', 'tr', 'td'])
            if parent and parent not in containers:
                containers.append(parent)

        seen_entries = set()

        for container in containers:
            try:
                text = container.get_text(separator=' ', strip=True)

                # Look for names with academic titles
                name = ''

                # Try to find name in headings
                heading = container.find(['h1', 'h2', 'h3', 'h4', 'h5', 'strong', 'b'])
                if heading:
                    name = heading.get_text(strip=True)

                # Try to find name in links
                if not name or len(name) < 3:
                    name_link = container.find('a', class_=re.compile(r'(name|person|profile)', re.I))
                    if name_link:
                        name = name_link.get_text(strip=True)

                # Try to find name with title pattern
                if not name or len(name) < 3:
                    name_match = re.search(r'((?:Prof\.|Dr\.|Professor)\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)', text)
                    if name_match:
                        name = name_match.group(1)

                if not name or len(name) < 3 or len(name) > 150:
                    continue

                # Clean name
                name = re.sub(r'\s+', ' ', name).strip()

                # Skip if we've seen this name
                if name in seen_entries:
                    continue
                seen_entries.add(name)

                # Extract all information
                emails = self.extract_all_emails(container)
                phones = self.extract_phone_numbers(text)
                office = self.extract_office_location(text)

                # Extract position/title
                position = ''
                position_patterns = [
                    r'(Professor|Associate Professor|Assistant Professor|Lecturer|Senior Lecturer|Research Fellow)',
                    r'(Full Professor|Emeritus Professor|Visiting Professor)',
                    r'(Chair of|Head of|Director of).{0,50}',
                ]
                for pattern in position_patterns:
                    match = re.search(pattern, text, re.I)
                    if match:
                        position = match.group(0).strip()
                        break

                # Extract research areas/interests
                research = ''
                research_elem = container.find(text=re.compile(r'(Research|Interest|Field|Area)', re.I))
                if research_elem:
                    parent = research_elem.find_parent()
                    if parent:
                        research = parent.get_text(strip=True)[:500]

                # Get profile URL
                profile_url = ''
                profile_link = container.find('a', href=True)
                if profile_link:
                    profile_url = urljoin(url, profile_link['href'])

                # Compile result
                result = {
                    'Name': name,
                    'Email': '; '.join(emails) if emails else '',
                    'Phone': '; '.join(phones[:3]) if phones else '',
                    'Office': office,
                    'Position': position,
                    'Research Areas': research[:300] if research else '',
                    'Profile URL': profile_url,
                    'University': university_name,
                    'Source URL': url
                }

                results.append(result)

            except Exception as e:
                continue

        return results

    def fetch_page_with_fallbacks(self, url, method='requests'):
        """Try multiple methods to fetch a page"""
        soup = None

        # Method 1: Regular requests
        if method == 'requests' or method == 'all':
            try:
                response = requests.get(url, headers=self.headers, timeout=20, verify=False)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    return soup
            except:
                pass

        # Method 2: Selenium
        if (method == 'selenium' or method == 'all') and self.driver:
            try:
                self.driver.get(url)
                time.sleep(3)
                soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                return soup
            except:
                pass

        # Method 3: requests-html (for JS-heavy sites)
        if (method == 'requests-html' or method == 'all') and self.html_session:
            try:
                response = self.html_session.get(url, timeout=20)
                response.html.render(timeout=20)
                soup = BeautifulSoup(response.html.html, 'html.parser')
                return soup
            except:
                pass

        return soup

    def get_all_links(self, soup, base_url, domain):
        """Get all internal links from a page"""
        links = set()

        for link in soup.find_all('a', href=True):
            href = link['href']
            full_url = urljoin(base_url, href)

            # Only include links from same domain
            if urlparse(full_url).netloc == domain:
                # Remove fragments and query params for deduplication
                clean_url = full_url.split('#')[0].split('?')[0]
                links.add(clean_url)

        return links

    def crawl_university(self, start_url, university_name, max_pages=None):
        """Recursively crawl all pages of a university"""
        if max_pages is None:
            max_pages = self.max_pages

        print(f"\n{'='*70}")
        print(f"🎓 CRAWLING: {university_name}")
        print(f"{'='*70}")
        print(f"Starting URL: {start_url}")
        print(f"Max pages: {max_pages}")

        domain = urlparse(start_url).netloc
        to_visit = [start_url]
        visited = set()
        faculty_data = []

        # Priority keywords - visit these pages first
        priority_keywords = ['faculty', 'staff', 'people', 'team', 'profile', 'person', 'member',
                           'professor', 'researcher', 'contact', 'directory']

        pages_scraped = 0

        while to_visit and pages_scraped < max_pages:
            # Sort to_visit by priority
            to_visit.sort(key=lambda x: any(kw in x.lower() for kw in priority_keywords), reverse=True)

            url = to_visit.pop(0)

            if url in visited:
                continue

            visited.add(url)
            pages_scraped += 1

            print(f"\n[{pages_scraped}/{max_pages}] 📄 {url[:80]}...")

            # Try multiple methods to fetch the page
            soup = self.fetch_page_with_fallbacks(url, method='all')

            if not soup:
                print(f"  ⚠️  Failed to fetch")
                continue

            # Extract data from this page
            page_data = self.extract_comprehensive_data(soup, url, university_name)

            if page_data:
                faculty_data.extend(page_data)
                print(f"  ✅ Found {len(page_data)} entries")
                for entry in page_data:
                    print(f"    • {entry['Name'][:50]} {'📧 ' + entry['Email'][:30] if entry['Email'] else '❌ no email'}")

            # Get all links on this page
            new_links = self.get_all_links(soup, url, domain)

            # Add new links to visit queue
            for link in new_links:
                if link not in visited and link not in to_visit:
                    # Prioritize faculty/staff pages
                    if any(kw in link.lower() for kw in priority_keywords):
                        to_visit.insert(0, link)
                    else:
                        to_visit.append(link)

            # Small delay to be respectful
            time.sleep(0.5)

        print(f"\n{'='*70}")
        print(f"✅ COMPLETED: {university_name}")
        print(f"Pages scraped: {pages_scraped}")
        print(f"Total entries found: {len(faculty_data)}")
        print(f"Entries with emails: {sum(1 for e in faculty_data if e['Email'])}")
        print(f"{'='*70}")

        return faculty_data

    def scrape_all_universities(self, university_urls):
        """Scrape all universities with comprehensive crawling"""
        all_results = []

        print("="*70)
        print("🌐 ULTRA-COMPREHENSIVE UNIVERSITY SCRAPER")
        print("="*70)
        print(f"Universities to scrape: {len(university_urls)}")
        print(f"Max pages per university: {self.max_pages}")
        print("="*70)

        for i, (name, url) in enumerate(university_urls.items(), 1):
            print(f"\n\n{'#'*70}")
            print(f"# {i}/{len(university_urls)}: {name}")
            print(f"{'#'*70}")

            try:
                data = self.crawl_university(url, name, max_pages=self.max_pages)
                all_results.extend(data)

                # Save individual university file
                if data:
                    self.save_to_excel(data, f"{name.lower().replace(' ', '_')}_complete.xlsx")

                time.sleep(2)

            except Exception as e:
                print(f"❌ ERROR: {e}")
                import traceback
                traceback.print_exc()

        # Save master file with ALL data
        if all_results:
            self.save_to_excel(all_results, "ALL_UNIVERSITIES_COMPLETE.xlsx")
            self.save_to_json(all_results, "ALL_UNIVERSITIES_COMPLETE.json")

        # Print final summary
        self.print_summary(all_results, university_urls)

        if self.driver:
            self.driver.quit()

        return all_results

    def save_to_excel(self, data, filename):
        """Save data to Excel file"""
        if not data:
            print(f"⚠️  No data to save for {filename}")
            return

        df = pd.DataFrame(data)
        df.to_excel(filename, index=False, engine='openpyxl')

        emails_count = sum(1 for entry in data if entry.get('Email'))
        print(f"💾 SAVED: {filename}")
        print(f"   Entries: {len(data)}, With emails: {emails_count} ({emails_count/len(data)*100:.1f}%)")

    def save_to_json(self, data, filename):
        """Save data to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"💾 SAVED: {filename}")

    def print_summary(self, all_results, university_urls):
        """Print comprehensive summary"""
        print("\n\n" + "="*70)
        print("📊 FINAL COMPREHENSIVE SUMMARY")
        print("="*70)

        total_entries = len(all_results)
        total_with_emails = sum(1 for e in all_results if e.get('Email'))
        total_with_phones = sum(1 for e in all_results if e.get('Phone'))
        total_with_office = sum(1 for e in all_results if e.get('Office'))

        print(f"Total Universities Scraped: {len(university_urls)}")
        print(f"Total Entries Found: {total_entries}")
        print(f"")
        print(f"Entries with Emails: {total_with_emails} ({total_with_emails/total_entries*100 if total_entries else 0:.1f}%)")
        print(f"Entries with Phones: {total_with_phones} ({total_with_phones/total_entries*100 if total_entries else 0:.1f}%)")
        print(f"Entries with Office: {total_with_office} ({total_with_office/total_entries*100 if total_entries else 0:.1f}%)")

        print("\n" + "-"*70)
        print("BREAKDOWN BY UNIVERSITY:")
        print("-"*70)

        by_university = defaultdict(list)
        for entry in all_results:
            by_university[entry['University']].append(entry)

        for uni_name, entries in by_university.items():
            with_email = sum(1 for e in entries if e.get('Email'))
            print(f"{uni_name:40s} {len(entries):4d} entries, {with_email:4d} emails ({with_email/len(entries)*100:.1f}%)")

        print("="*70)
        print("✅ SCRAPING COMPLETE!")
        print("="*70)


def main():
    # Define all universities to scrape
    universities = {
        'University of Mannheim': 'https://www.uni-mannheim.de/',
        'University of Cologne Economics': 'https://economics.uni-koeln.de/de/personen/faculty-and-post-docs',
        'University of Hamburg EDLE': 'https://edle-phd.eu/team_groups/university-of-hamburg/',
        'Tsinghua University SPPM': 'https://www.sppm.tsinghua.edu.cn/english/Faculty/Full_time_Faculty.htm',
        'Peking University NSD': 'https://en.nsd.pku.edu.cn/faculty/fulltime/y/520194.htm',
        'Renmin University SPAP': 'http://en.spap.ruc.edu.cn/staff/faculty1/index.htm',
        'University of Vienna': 'https://www.univie.ac.at/en/',
        'Comenius University Bratislava': 'https://uniba.sk/en/',
        'Slovak Academy of Sciences': 'https://www.sav.sk/?lang=en',
    }

    # Create scraper with max 500 pages per university (adjust as needed)
    scraper = UltraComprehensiveScraper(max_pages_per_domain=500)

    # Run comprehensive scraping
    results = scraper.scrape_all_universities(universities)

    print(f"\n🎉 All done! Check the Excel and JSON files in the current directory.")


if __name__ == "__main__":
    main()
