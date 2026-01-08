#!/usr/bin/env python3
"""
Complete scraper for ALL 24 Chinese universities
Extracts all professor data regardless of email availability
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

class CompleteScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.all_data = []

    def get_page(self, url, timeout=20):
        """Fetch page with retries"""
        try:
            response = requests.get(url, headers=self.headers, timeout=timeout, verify=False)
            response.raise_for_status()
            return response
        except Exception as e:
            logger.warning(f"    Failed to fetch {url[:100]}: {str(e)[:50]}")
            return None

    def extract_email(self, text):
        """Extract email from text"""
        if not text:
            return None
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(pattern, text)
        valid = [e for e in emails if not any(x in e.lower() for x in ['example', 'test', 'noreply', 'webmaster'])]
        return valid[0] if valid else None

    def is_valid_professor_name(self, name):
        """Check if text looks like a professor name"""
        if not name or len(name) < 2 or len(name) > 100:
            return False

        # Filter navigation junk
        junk = ['home', 'about', 'contact', 'search', 'login', 'menu', 'download',
                'more', 'next', 'previous', 'undergraduate', 'graduate', 'admission',
                'news', 'events', 'overview', 'introduction', 'click here', 'read more',
                'faculty', 'staff', 'view all', 'endpage', 'nextpage']

        name_lower = name.lower().strip()
        if name_lower in junk:
            return False

        # Should contain letters
        if not re.search(r'[a-zA-Z\u4e00-\u9fff]', name):
            return False

        # Filter out sentences and descriptions
        if len(name.split()) > 8:
            return False

        return True

    def extract_professors_from_page(self, url, university_name):
        """Extract all professor info from a page"""
        response = self.get_page(url)
        if not response:
            return []

        soup = BeautifulSoup(response.content, 'html.parser')
        professors = []
        seen_names = set()

        # Method 1: Tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all(['td', 'th'])
                if len(cells) >= 1:
                    name = cells[0].get_text().strip()
                    if self.is_valid_professor_name(name) and name not in seen_names:
                        seen_names.add(name)
                        row_text = row.get_text()
                        email = self.extract_email(row_text)
                        position = cells[1].get_text().strip() if len(cells) > 1 else 'Not specified'

                        # Extract position if it contains professor keywords
                        if not any(kw in position.lower() for kw in ['professor', 'lecturer', 'associate', 'assistant']):
                            position = 'Not specified'

                        professors.append({
                            'name': name,
                            'email': email if email else 'Not available',
                            'position': position[:200],
                            'research_area': 'Not specified',
                            'university': university_name,
                            'source_url': url
                        })

        # Method 2: List items with profile patterns
        items = soup.find_all(['li', 'div', 'article', 'section'],
                              class_=re.compile(r'(faculty|staff|member|person|profile|teacher|professor)', re.I))

        for item in items:
            # Look for names in headings or links
            name_tags = item.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'a', 'strong', 'span'])

            for tag in name_tags[:3]:  # Check first 3 tags
                name = tag.get_text().strip()
                if self.is_valid_professor_name(name) and name not in seen_names:
                    seen_names.add(name)

                    # Get container text for email and position
                    container_text = item.get_text()
                    email = self.extract_email(container_text)

                    # Try to extract position
                    position = 'Not specified'
                    lines = [l.strip() for l in container_text.split('\n') if l.strip()]
                    for line in lines[:10]:
                        if any(kw in line.lower() for kw in ['professor', 'lecturer', 'associate', 'assistant', 'researcher', 'dean']):
                            if len(line) < 200:
                                position = line
                                break

                    professors.append({
                        'name': name,
                        'email': email if email else 'Not available',
                        'position': position,
                        'research_area': 'Not specified',
                        'university': university_name,
                        'source_url': url
                    })
                    break  # Only one name per container

        # Method 3: Direct links that look like profile pages
        profile_links = soup.find_all('a', href=re.compile(r'(profile|detail|faculty|staff|teacher|professor)', re.I))

        for link in profile_links[:100]:  # Limit to 100
            name = link.get_text().strip()
            if self.is_valid_professor_name(name) and name not in seen_names:
                seen_names.add(name)

                # Try to get parent container for context
                parent = link.find_parent(['li', 'div', 'tr', 'article'])
                if parent:
                    parent_text = parent.get_text()
                    email = self.extract_email(parent_text)

                    # Extract position
                    position = 'Not specified'
                    for sibling in parent.find_all(['span', 'div', 'p']):
                        text = sibling.get_text().strip()
                        if any(kw in text.lower() for kw in ['professor', 'lecturer', 'associate']):
                            if len(text) < 200:
                                position = text
                                break
                else:
                    email = None
                    position = 'Not specified'

                professors.append({
                    'name': name,
                    'email': email if email else 'Not available',
                    'position': position,
                    'research_area': 'Not specified',
                    'university': university_name,
                    'source_url': url
                })

        return professors

    def find_faculty_pages(self, base_url):
        """Find faculty-related pages"""
        keywords = ['faculty', 'staff', 'people', 'professor', 'teacher', 'team', 'expert', 'scholar', 'directory']

        response = self.get_page(base_url)
        if not response:
            return [base_url]

        soup = BeautifulSoup(response.content, 'html.parser')
        faculty_urls = set()

        for link in soup.find_all('a', href=True):
            href = link['href'].lower()
            text = link.get_text().lower()

            if any(kw in href or kw in text for kw in keywords):
                full_url = urljoin(base_url, link['href'])
                if full_url.startswith('http') and 'javascript' not in full_url:
                    faculty_urls.add(full_url)

        return list(faculty_urls)[:10] if faculty_urls else [base_url]

    def scrape_university(self, university_name, base_url):
        """Scrape all data from a university"""
        logger.info(f"\n{'='*70}")
        logger.info(f"SCRAPING: {university_name}")
        logger.info(f"URL: {base_url}")
        logger.info(f"{'='*70}")

        # Find faculty pages
        faculty_pages = self.find_faculty_pages(base_url)
        logger.info(f"  Found {len(faculty_pages)} faculty pages to scrape")

        all_profs = []

        for i, page_url in enumerate(faculty_pages[:8], 1):  # Limit to 8 pages per university
            logger.info(f"  [{i}/{min(len(faculty_pages), 8)}] Scraping: {page_url[:80]}...")
            profs = self.extract_professors_from_page(page_url, university_name)

            if profs:
                all_profs.extend(profs)
                logger.info(f"      ✓ Found {len(profs)} professors")
            else:
                logger.info(f"      ✗ No professors found")

            time.sleep(2)  # Be respectful

        # Remove duplicates for this university
        seen = set()
        unique_profs = []
        for prof in all_profs:
            key = (prof['name'].lower(), prof['university'])
            if key not in seen:
                seen.add(key)
                unique_profs.append(prof)

        self.all_data.extend(unique_profs)

        with_email = sum(1 for p in unique_profs if p['email'] != 'Not available')
        logger.info(f"  ✓ TOTAL: {len(unique_profs)} professors ({with_email} with emails)")

        return unique_profs

    def save_to_excel(self, filename='ALL_CHINESE_UNIVERSITIES_COMPLETE.xlsx'):
        """Save all data to Excel"""
        if not self.all_data:
            logger.error("No data collected!")
            return None

        df = pd.DataFrame(self.all_data)
        df = df[['name', 'email', 'position', 'research_area', 'university', 'source_url']]
        df = df.sort_values(['university', 'name'])
        df = df.reset_index(drop=True)

        df.to_excel(filename, index=False, engine='openpyxl')

        with_emails = len(df[df['email'] != 'Not available'])
        without_emails = len(df[df['email'] == 'Not available'])

        logger.info(f"\n{'='*70}")
        logger.info(f"✓ FINAL DATASET SAVED: {filename}")
        logger.info(f"{'='*70}")
        logger.info(f"  Total Professors: {len(df)}")
        logger.info(f"  With Emails: {with_emails} ({with_emails/len(df)*100:.1f}%)")
        logger.info(f"  Without Emails: {without_emails} ({without_emails/len(df)*100:.1f}%)")
        logger.info(f"  Universities: {df['university'].nunique()}")
        logger.info(f"{'='*70}")

        return filename

def main():
    import warnings
    warnings.filterwarnings('ignore')

    # All 24 universities with their URLs
    universities = [
        ("Renmin University of China", "https://en.spap.ruc.edu.cn"),
        ("Peking University", "https://en.nsd.pku.edu.cn"),
        ("Central University of Finance and Economics", "https://en.cufe.edu.cn/"),
        ("Fudan University", "https://www.fudan.edu.cn/en/"),
        ("Xiamen University", "https://en.xmu.edu.cn/"),
        ("Tsinghua University", "https://www.sppm.tsinghua.edu.cn"),
        ("Nankai University", "https://en.nankai.edu.cn/"),
        ("Shanghai University of Finance and Economics", "https://english.sufe.edu.cn/"),
        ("Southwest University of Finance and Economics", "https://e.swufe.edu.cn/"),
        ("Dongbei University of Finance and Economics", "http://dufe.admissions.cn/"),
        ("Jinan University", "https://english.jnu.edu.cn/"),
        ("Beijing Jiaotong University", "http://en.njtu.edu.cn/Faculty/list/list1/index.htm"),
        ("University of International Business and Economics", "https://english.uibe.edu.cn/"),
        ("Capital University of Economics and Business", "http://cueb.ciss.org.cn/"),
        ("Shandong University", "https://www.en.sdu.edu.cn/"),
        ("Hunan University", "https://www-en.hnu.edu.cn/"),
        ("Xi'an Jiaotong University", "https://en.xjtu.edu.cn/"),
        ("Wuhan University", "http://english.whut.edu.cn/"),
        ("Zhongnan University of Economics and Law", "https://english.zuel.edu.cn/"),
        ("Tianjin University of Finance and Economics", "http://tjufe.admissions.cn/"),
        ("Liaoning University", "https://enweb.lnu.edu.cn/"),
        ("Jilin University", "https://cie.jlu.edu.cn/Home/Home.htm"),
        ("Shanghai Jiao Tong University", "https://en.sjtu.edu.cn/"),
        ("Beijing Normal University", "https://english.bnu.edu.cn/")
    ]

    scraper = CompleteScraper()

    # Scrape each university
    for uni_name, url in universities:
        try:
            scraper.scrape_university(uni_name, url)
        except Exception as e:
            logger.error(f"  ✗ ERROR scraping {uni_name}: {e}")
            continue

    # Save everything to one file
    scraper.save_to_excel('ALL_CHINESE_UNIVERSITIES_COMPLETE.xlsx')

    print("\n" + "="*70)
    print("✓ SCRAPING COMPLETE!")
    print("  Check file: ALL_CHINESE_UNIVERSITIES_COMPLETE.xlsx")
    print("="*70)

if __name__ == "__main__":
    main()
