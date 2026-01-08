#!/usr/bin/env python3
"""
Deep scraper - Goes into individual professor profile pages to find emails
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import re
from urllib.parse import urljoin
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

class DeepScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.professors = []
        self.processed_urls = set()

    def get_page(self, url, timeout=15):
        """Fetch page"""
        try:
            response = requests.get(url, headers=self.headers, timeout=timeout, verify=False)
            response.raise_for_status()
            return response
        except:
            return None

    def extract_emails(self, soup):
        """Extract all emails from page"""
        emails = set()

        # From text content
        text = soup.get_text()
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        found = re.findall(email_pattern, text)
        emails.update(found)

        # From mailto links
        for link in soup.find_all('a', href=re.compile(r'mailto:', re.I)):
            email = link['href'].replace('mailto:', '').split('?')[0].strip()
            emails.add(email)

        # Filter out fake emails
        valid = [e for e in emails if not any(x in e.lower() for x in ['example', 'test', 'noreply', 'webmaster'])]

        return list(valid)

    def extract_research_area(self, soup):
        """Extract research interests/areas"""
        research_keywords = ['research interest', 'research area', 'research field',
                            'expertise', 'specialization', 'area of interest']

        text = soup.get_text().lower()

        for keyword in research_keywords:
            if keyword in text:
                # Try to extract the section
                paragraphs = soup.find_all(['p', 'div', 'li'])
                for p in paragraphs:
                    p_text = p.get_text()
                    if keyword in p_text.lower():
                        # Get text after keyword
                        parts = p_text.split(':', 1)
                        if len(parts) > 1:
                            research = parts[1].strip()
                            return research[:300]  # Limit length

        return 'Not specified'

    def scrape_profile_page(self, url, name, university):
        """Scrape individual professor profile page"""
        if url in self.processed_urls:
            return None

        self.processed_urls.add(url)

        response = self.get_page(url)
        if not response:
            return None

        soup = BeautifulSoup(response.content, 'html.parser')

        # Extract emails
        emails = self.extract_emails(soup)
        email = emails[0] if emails else None

        # Extract position/title
        position = 'Not specified'
        for tag in soup.find_all(['h1', 'h2', 'h3', 'span', 'div'], class_=re.compile(r'(title|position|rank)', re.I)):
            text = tag.get_text().strip()
            if any(kw in text.lower() for kw in ['professor', 'associate', 'assistant', 'lecturer']):
                position = text
                break

        # Extract research area
        research = self.extract_research_area(soup)

        if email:
            return {
                'name': name,
                'email': email,
                'position': position,
                'research_area': research,
                'university': university,
                'source_url': url
            }

        return None

    def find_and_scrape_profiles(self, faculty_page_url, university_name):
        """Find professor profile links and scrape them"""
        response = self.get_page(faculty_page_url)
        if not response:
            return []

        soup = BeautifulSoup(response.content, 'html.parser')
        professors = []

        # Find profile links
        profile_links = []

        # Method 1: Links with professor-related href patterns
        for link in soup.find_all('a', href=True):
            href = link['href'].lower()
            if any(kw in href for kw in ['profile', 'detail', 'faculty', 'staff', 'people', 'member', 'professor']):
                full_url = urljoin(faculty_page_url, link['href'])
                name = link.get_text().strip()

                if name and len(name) > 2 and len(name) < 100:
                    profile_links.append((name, full_url))

        # Method 2: Look for structured lists with names
        for item in soup.find_all(['li', 'div', 'tr'], class_=re.compile(r'(faculty|staff|member|person)', re.I)):
            name_tag = item.find(['a', 'h3', 'h4', 'strong'])
            if name_tag:
                link = name_tag.find('a') if name_tag.name != 'a' else name_tag
                if link and link.get('href'):
                    full_url = urljoin(faculty_page_url, link['href'])
                    name = name_tag.get_text().strip()

                    if name and len(name) > 2 and len(name) < 100:
                        profile_links.append((name, full_url))

        # Remove duplicates
        profile_links = list(set(profile_links))

        logger.info(f"Found {len(profile_links)} profile links on {faculty_page_url}")

        # Scrape each profile (limit to 50 per page to avoid overload)
        for i, (name, url) in enumerate(profile_links[:50]):
            logger.info(f"  [{i+1}/{min(len(profile_links), 50)}] Scraping profile: {name}")

            prof_data = self.scrape_profile_page(url, name, university_name)
            if prof_data:
                professors.append(prof_data)
                logger.info(f"    ✓ Found email: {prof_data['email']}")

            time.sleep(1)  # Respectful delay

        return professors

    def scrape_university_deep(self, university_name, faculty_pages):
        """Deep scrape a university"""
        logger.info(f"\n{'='*60}")
        logger.info(f"DEEP SCRAPING: {university_name}")
        logger.info(f"{'='*60}")

        for page_url in faculty_pages[:5]:  # Limit to 5 faculty pages per university
            logger.info(f"\nProcessing faculty page: {page_url}")
            profs = self.find_and_scrape_profiles(page_url, university_name)
            self.professors.extend(profs)
            time.sleep(2)

        count = len([p for p in self.professors if p['university'] == university_name])
        logger.info(f"\n✓ Total professors with emails for {university_name}: {count}")

    def save_to_excel(self, filename='DEEP_SCRAPED_PROFESSORS.xlsx'):
        """Save results"""
        if not self.professors:
            logger.warning("No professors found!")
            return None

        # Remove duplicates
        seen = set()
        unique = []
        for prof in self.professors:
            key = (prof['email'], prof['university'])
            if key not in seen:
                seen.add(key)
                unique.append(prof)

        df = pd.DataFrame(unique)
        df = df[['name', 'email', 'position', 'research_area', 'university', 'source_url']]
        df = df.sort_values(['university', 'name'])

        df.to_excel(filename, index=False, engine='openpyxl')

        logger.info(f"\n{'='*60}")
        logger.info(f"✓ SAVED: {filename}")
        logger.info(f"  Total professors: {len(unique)}")
        logger.info(f"  Universities: {df['university'].nunique()}")
        logger.info(f"{'='*60}")

        return filename

def main():
    import warnings
    warnings.filterwarnings('ignore')

    # Key faculty page URLs for each university
    university_faculty_pages = {
        "Peking University": [
            "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm",
            "https://en.nsd.pku.edu.cn/faculty/emeritus/index.htm"
        ],
        "Tsinghua University": [
            "https://www.sppm.tsinghua.edu.cn/english/infolist_en.jsp?columnId=002001001"
        ],
        "Beijing Jiaotong University": [
            "http://en.njtu.edu.cn/Faculty/list/list1/index.htm"
        ],
        "Nankai University": [
            "https://en.nankai.edu.cn/Faculty/list.htm"
        ],
        "Renmin University of China": [
            "https://en.spap.ruc.edu.cn/Faculty/Faculty_Directory.htm"
        ],
        "Xiamen University": [
            "https://en.xmu.edu.cn/academics_research/colleges.htm"
        ],
        "Central University of Finance and Economics": [
            "https://sice.cufe.edu.cn/admissions/index.htm"
        ],
        "Shanghai Jiao Tong University": [
            "https://en.sjtu.edu.cn/guide/faculty_staff"
        ],
        "Jinan University": [
            "https://english.jnu.edu.cn/academics/list.htm"
        ],
        "Zhongnan University of Economics and Law": [
            "https://english.zuel.edu.cn/faculty/list.htm"
        ]
    }

    scraper = DeepScraper()

    for university, pages in university_faculty_pages.items():
        try:
            scraper.scrape_university_deep(university, pages)
        except Exception as e:
            logger.error(f"Error scraping {university}: {e}")
            continue

    scraper.save_to_excel('DEEP_SCRAPED_PROFESSORS.xlsx')

if __name__ == "__main__":
    main()
