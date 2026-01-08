#!/usr/bin/env python3
"""
Comprehensive final attempt - Try alternative URLs and department pages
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

class ComprehensiveScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.professors = []

    def get_page(self, url, timeout=15):
        try:
            response = requests.get(url, headers=self.headers, timeout=timeout, verify=False)
            response.raise_for_status()
            return response
        except:
            return None

    def extract_emails_from_text(self, text):
        """Extract all valid emails"""
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(pattern, text)
        # Filter valid emails
        valid = []
        for email in emails:
            if not any(x in email.lower() for x in ['example', 'test', 'noreply', 'webmaster', 'admin', 'info']):
                valid.append(email)
        return list(set(valid))

    def extract_professors_from_page(self, url, university_name):
        """Extract professor info from any page"""
        response = self.get_page(url)
        if not response:
            return []

        soup = BeautifulSoup(response.content, 'html.parser')
        page_text = soup.get_text()

        # Find all emails on the page
        emails = self.extract_emails_from_text(page_text)

        if not emails:
            return []

        professors = []

        # Try to associate emails with names
        # Look for tables or lists that might have professor info
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all(['td', 'th'])
                if len(cells) >= 2:
                    row_text = row.get_text()
                    row_emails = self.extract_emails_from_text(row_text)

                    if row_emails:
                        # Try to find name in the row
                        name = cells[0].get_text().strip()

                        # Clean name
                        if name and len(name) > 2 and len(name) < 100:
                            # Check if it looks like a name
                            if not any(x in name.lower() for x in ['email', 'contact', 'tel', 'phone', 'address']):
                                position = cells[1].get_text().strip() if len(cells) > 1 else 'Not specified'

                                professors.append({
                                    'name': name,
                                    'email': row_emails[0],
                                    'position': position[:200],
                                    'research_area': 'Not specified',
                                    'university': university_name,
                                    'source_url': url
                                })

        # Also try lists
        if not professors:
            lists = soup.find_all(['ul', 'ol', 'div'])
            for lst in lists:
                items = lst.find_all(['li', 'div', 'p'])
                for item in items:
                    item_text = item.get_text()
                    item_emails = self.extract_emails_from_text(item_text)

                    if item_emails:
                        # Try to extract name
                        lines = [l.strip() for l in item_text.split('\n') if l.strip()]
                        name = None

                        for line in lines[:5]:
                            # Look for name patterns
                            if len(line) > 2 and len(line) < 100:
                                # Check if it's not an email or URL
                                if '@' not in line and 'http' not in line.lower():
                                    # Check if it could be a name
                                    words = line.split()
                                    if 2 <= len(words) <= 6:
                                        name = line
                                        break

                        if name:
                            professors.append({
                                'name': name,
                                'email': item_emails[0],
                                'position': 'Not specified',
                                'research_area': 'Not specified',
                                'university': university_name,
                                'source_url': url
                            })

        return professors

    def try_multiple_urls(self, university_name, url_list):
        """Try multiple URLs for a university"""
        logger.info(f"\n{'='*60}")
        logger.info(f"Scraping: {university_name}")
        logger.info(f"Trying {len(url_list)} URLs")
        logger.info(f"{'='*60}")

        found = []

        for url in url_list:
            logger.info(f"  Trying: {url}")
            profs = self.extract_professors_from_page(url, university_name)
            if profs:
                found.extend(profs)
                logger.info(f"    ✓ Found {len(profs)} professors with emails")
            else:
                logger.info(f"    ✗ No emails found")
            time.sleep(2)

        self.professors.extend(found)
        logger.info(f"Total for {university_name}: {len(found)} professors")

    def save_to_excel(self, filename='COMPREHENSIVE_PROFESSORS_FINAL.xlsx'):
        """Save all data"""
        if not self.professors:
            logger.warning("No data collected!")
            return None

        # Remove duplicates
        seen = set()
        unique = []
        for prof in self.professors:
            key = (prof['email'].lower(), prof['university'])
            if key not in seen:
                seen.add(key)
                unique.append(prof)

        df = pd.DataFrame(unique)
        df = df[['name', 'email', 'position', 'research_area', 'university', 'source_url']]
        df = df.sort_values(['university', 'name'])

        df.to_excel(filename, index=False, engine='openpyxl')

        logger.info(f"\n{'='*60}")
        logger.info(f"✓ SAVED: {filename}")
        logger.info(f"Total: {len(unique)} professors")
        logger.info(f"Universities: {df['university'].nunique()}")
        logger.info(f"{'='*60}")

        return filename

def main():
    import warnings
    warnings.filterwarnings('ignore')

    # Comprehensive URL list - trying multiple approaches
    university_urls = {
        "Tsinghua University": [
            "https://www.sem.tsinghua.edu.cn/en/faculty",
            "https://www.sppm.tsinghua.edu.cn/english/Faculty1/Faculty_Directory.htm",
        ],
        "Peking University": [
            "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm",
            "https://econ.pku.edu.cn/english/people/faculty/index.htm",
            "https://www.gsm.pku.edu.cn/faculty.html",
        ],
        "Fudan University": [
            "https://www.soe.fudan.edu.cn/teacher/getTeacherList.do",
            "https://econ.fudan.edu.cn/en/",
        ],
        "Shanghai Jiao Tong University": [
            "https://www.acem.sjtu.edu.cn/en/faculty",
            "https://www.antai.sjtu.edu.cn/en/faculty",
        ],
        "Beijing Jiaotong University": [
            "http://en.njtu.edu.cn/Faculty/list/list1/index.htm",
            "http://econ.bjtu.edu.cn/En/Faculty/Faculty1.htm",
        ],
        "Renmin University of China": [
            "https://en.spap.ruc.edu.cn/Faculty/Faculty_Directory.htm",
            "http://econ.ruc.edu.cn/English/Faculty.htm",
        ],
        "Nankai University": [
            "https://en.nankai.edu.cn/Faculty/list.htm",
            "http://en.nankai.edu.cn/academics/schoolofeconomics/",
        ],
        "Xiamen University": [
            "https://en.xmu.edu.cn/academics_research/colleges.htm",
            "https://wise.xmu.edu.cn/en/people/faculty.html",
        ],
        "Central University of Finance and Economics": [
            "https://sice.cufe.edu.cn/admissions/index.htm",
            "https://en.cufe.edu.cn/Schools/Schools.htm",
        ],
        "Shandong University": [
            "http://www.econ.sdu.edu.cn/English/Faculty.htm",
            "https://www.en.sdu.edu.cn/Faculty_Staff.htm",
        ],
        "Wuhan University": [
            "http://www.ems.whu.edu.cn/english/Faculty.htm",
            "http://english.whut.edu.cn/acad/",
        ],
        "Zhongnan University of Economics and Law": [
            "https://english.zuel.edu.cn/faculty/list.htm",
            "http://www.zuel.edu.cn/english/Faculty.htm",
        ],
        "Jinan University": [
            "https://english.jnu.edu.cn/academics/list.htm",
            "https://ies.jnu.edu.cn/English/Faculty/Faculty.htm",
        ],
        "Xi'an Jiaotong University": [
            "https://som.xjtu.edu.cn/en/faculty.htm",
            "https://en.xjtu.edu.cn/academics.html",
        ],
        "Hunan University": [
            "http://www-en.hnu.edu.cn/info/1014/1128.htm",
            "http://bschool.hnu.edu.cn/english/Faculty.htm",
        ],
    }

    scraper = ComprehensiveScraper()

    for university, urls in university_urls.items():
        try:
            scraper.try_multiple_urls(university, urls)
        except Exception as e:
            logger.error(f"Error with {university}: {e}")
            continue

    scraper.save_to_excel('COMPREHENSIVE_PROFESSORS_FINAL.xlsx')

    print("\n" + "="*60)
    print("COMPREHENSIVE SCRAPING COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()
