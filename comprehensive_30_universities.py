#!/usr/bin/env python3
"""
Comprehensive scraper for 30 Chinese universities
Focus on Economics, Environmental Economics, Energy Economics, Policy, Governance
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

class ComprehensiveEconomicsScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.all_professors = []

    def get_page(self, url, timeout=20):
        """Fetch page with error handling"""
        try:
            response = requests.get(url, headers=self.headers, timeout=timeout, verify=False)
            response.raise_for_status()
            return response
        except Exception as e:
            logger.warning(f"    ✗ Failed: {str(e)[:50]}")
            return None

    def extract_email(self, text):
        """Extract email from text"""
        if not text:
            return None
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(pattern, text)
        valid = [e for e in emails if not any(x in e.lower() for x in ['example', 'test', 'noreply', 'webmaster', 'admin', 'info@'])]
        return valid[0] if valid else None

    def is_valid_name(self, name):
        """Check if name is valid"""
        if not name or len(name) < 2 or len(name) > 100:
            return False

        junk = ['home', 'about', 'contact', 'search', 'login', 'menu', 'download',
                'more', 'next', 'previous', 'click', 'read', 'view', 'all',
                'undergraduate', 'graduate', 'admission', 'news', 'events',
                'faculty', 'staff', 'department', 'school', 'college', 'institute']

        if name.lower().strip() in junk:
            return False

        if not re.search(r'[a-zA-Z\u4e00-\u9fff]', name):
            return False

        return True

    def extract_professors_from_page(self, url, university_name):
        """Extract professor info from page"""
        response = self.get_page(url)
        if not response:
            return []

        soup = BeautifulSoup(response.content, 'html.parser')
        professors = []
        seen = set()

        # Method 1: Tables
        for table in soup.find_all('table'):
            for row in table.find_all('tr'):
                cells = row.find_all(['td', 'th'])
                if len(cells) >= 1:
                    name = cells[0].get_text().strip()
                    if self.is_valid_name(name) and name not in seen:
                        seen.add(name)
                        text = row.get_text()
                        email = self.extract_email(text)
                        position = cells[1].get_text().strip() if len(cells) > 1 else 'Not specified'

                        professors.append({
                            'name': name,
                            'email': email if email else 'Not available',
                            'position': position[:200],
                            'research_area': 'Not specified',
                            'university': university_name,
                            'source_url': url
                        })

        # Method 2: Profile links and containers
        containers = soup.find_all(['li', 'div', 'article'],
                                   class_=re.compile(r'(faculty|staff|member|person|profile|teacher)', re.I))

        for container in containers[:200]:  # Limit to 200 per page
            name_tag = container.find(['h1', 'h2', 'h3', 'h4', 'a', 'strong'])
            if name_tag:
                name = name_tag.get_text().strip()
                if self.is_valid_name(name) and name not in seen:
                    seen.add(name)
                    text = container.get_text()
                    email = self.extract_email(text)

                    # Extract position
                    position = 'Not specified'
                    lines = [l.strip() for l in text.split('\n') if l.strip()]
                    for line in lines[:10]:
                        if any(kw in line.lower() for kw in ['professor', 'lecturer', 'researcher', 'associate', 'assistant']):
                            if len(line) < 150:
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

        # Method 3: Direct profile links
        links = soup.find_all('a', href=re.compile(r'(profile|detail|faculty|teacher|staff)', re.I))
        for link in links[:100]:
            name = link.get_text().strip()
            if self.is_valid_name(name) and name not in seen:
                seen.add(name)
                parent = link.find_parent(['li', 'div', 'tr'])
                email = None
                position = 'Not specified'

                if parent:
                    email = self.extract_email(parent.get_text())
                    for tag in parent.find_all(['span', 'div', 'p']):
                        text = tag.get_text().strip()
                        if any(kw in text.lower() for kw in ['professor', 'lecturer', 'researcher']):
                            position = text[:150]
                            break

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
        """Find faculty/professor pages"""
        keywords = ['faculty', 'staff', 'people', 'professor', 'teacher', 'team',
                   'expert', 'scholar', 'directory', 'academic', 'economics', 'researcher']

        response = self.get_page(base_url)
        if not response:
            return [base_url]

        soup = BeautifulSoup(response.content, 'html.parser')
        pages = set()

        for link in soup.find_all('a', href=True):
            href = link['href'].lower()
            text = link.get_text().lower()

            if any(kw in href or kw in text for kw in keywords):
                full_url = urljoin(base_url, link['href'])
                if full_url.startswith('http') and 'javascript' not in full_url:
                    pages.add(full_url)

        return list(pages)[:10] if pages else [base_url]

    def scrape_university(self, university_name, base_url):
        """Scrape a university"""
        logger.info(f"\n{'='*70}")
        logger.info(f"SCRAPING: {university_name}")
        logger.info(f"{'='*70}")

        faculty_pages = self.find_faculty_pages(base_url)
        logger.info(f"  Found {len(faculty_pages)} faculty pages")

        all_profs = []
        for i, page in enumerate(faculty_pages[:8], 1):
            logger.info(f"  [{i}/{min(len(faculty_pages), 8)}] {page[:80]}...")
            profs = self.extract_professors_from_page(page, university_name)
            if profs:
                all_profs.extend(profs)
                logger.info(f"      ✓ Found {len(profs)} professors")
            time.sleep(2)

        # Remove duplicates
        seen = set()
        unique = []
        for p in all_profs:
            key = (p['name'].lower(), p['university'])
            if key not in seen:
                seen.add(key)
                unique.append(p)

        self.all_professors.extend(unique)

        with_email = sum(1 for p in unique if p['email'] != 'Not available')
        logger.info(f"  ✓ Total: {len(unique)} professors ({with_email} with emails)")

        return unique

    def save_to_excel(self, filename='ALL_30_UNIVERSITIES_PROFESSORS.xlsx'):
        """Save all data"""
        if not self.all_professors:
            logger.error("No data collected!")
            return None

        df = pd.DataFrame(self.all_professors)
        df = df.sort_values(['university', 'name'])
        df.to_excel(filename, index=False, engine='openpyxl')

        with_emails = len(df[df['email'] != 'Not available'])

        logger.info(f"\n{'='*70}")
        logger.info(f"✓ SAVED: {filename}")
        logger.info(f"  Total: {len(df)} professors")
        logger.info(f"  With Emails: {with_emails} ({with_emails/len(df)*100:.1f}%)")
        logger.info(f"  Universities: {df['university'].nunique()}")
        logger.info(f"{'='*70}")

        return filename

def main():
    import warnings
    warnings.filterwarnings('ignore')

    # All 30 universities
    universities = [
        ("Central University of Finance and Economics", "https://en.cufe.edu.cn/"),
        ("Fudan University", "https://www.fudan.edu.cn/en/"),
        ("Xiamen University", "https://en.xmu.edu.cn/"),
        ("Nankai University", "https://en.nankai.edu.cn/"),
        ("Shanghai University of Finance and Economics", "https://english.sufe.edu.cn/"),
        ("Southwest University of Finance and Economics", "https://e.swufe.edu.cn/"),
        ("Dongbei University of Finance and Economics", "https://sie.dufe.edu.cn/en/au/au/"),
        ("Jinan University", "https://english.jnu.edu.cn/"),
        ("University of International Business and Economics", "https://english.uibe.edu.cn/"),
        ("Capital University of Economics and Business", "http://cueb.ciss.org.cn/"),
        ("Shandong University", "https://www.en.sdu.edu.cn/"),
        ("Hunan University", "https://www-en.hnu.edu.cn/"),
        ("Xi'an Jiaotong University", "https://en.xjtu.edu.cn/"),
        ("Wuhan University of Technology", "http://english.whut.edu.cn/"),
        ("Zhongnan University of Economics and Law", "https://english.zuel.edu.cn/"),
        ("Tianjin University of Finance and Economics", "http://tjufe.admissions.cn/"),
        ("Liaoning University", "https://enweb.lnu.edu.cn/"),
        ("Shanghai Jiao Tong University", "https://en.sjtu.edu.cn/"),
        ("Huazhong University of Science and Technology", "https://english.hust.edu.cn/"),
        ("Beijing Normal University", "https://english.bnu.edu.cn/"),
        ("Sun Yat-sen University", "https://www.sysu.edu.cn/sysuen/"),
        ("Nanjing Agricultural University", "https://english.njau.edu.cn/mainm.htm"),
        ("Beihang University", "https://is.buaa.edu.cn/en/"),
        ("Sichuan University", "https://en.scu.edu.cn/"),
        ("Northeastern University", "https://english.neu.edu.cn/"),
        ("East China Normal University", "https://english.ecnu.edu.cn/"),
        ("Xiangtan University", "https://en.xtu.edu.cn/"),
        ("Tongji University", "https://www.tongji.edu.cn/eng/index.htm"),
        ("China University of Geosciences", "https://en.cug.edu.cn/"),
        ("Chongqing University", "https://english.cqu.edu.cn/")
    ]

    scraper = ComprehensiveEconomicsScraper()

    for uni_name, url in universities:
        try:
            scraper.scrape_university(uni_name, url)
        except Exception as e:
            logger.error(f"  ✗ Error: {e}")
            continue

    scraper.save_to_excel('ALL_30_UNIVERSITIES_PROFESSORS.xlsx')

    print("\n" + "="*70)
    print("✓ SCRAPING COMPLETE!")
    print("  File: ALL_30_UNIVERSITIES_PROFESSORS.xlsx")
    print("="*70)

if __name__ == "__main__":
    main()
