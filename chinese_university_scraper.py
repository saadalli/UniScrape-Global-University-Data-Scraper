#!/usr/bin/env python3
"""
Chinese University Professor Data Scraper
Scrapes professor information from Chinese university websites
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import re
from urllib.parse import urljoin, urlparse
from typing import List, Dict
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class UniversityScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.professors = []

    def get_page(self, url, timeout=10):
        """Fetch a web page with error handling"""
        try:
            response = requests.get(url, headers=self.headers, timeout=timeout)
            response.raise_for_status()
            return response
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return None

    def extract_email(self, text):
        """Extract email addresses from text"""
        if not text:
            return None
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else None

    def find_faculty_pages(self, base_url):
        """Find faculty/staff pages from a university website"""
        faculty_keywords = [
            'faculty', 'staff', 'people', 'professor', 'teacher',
            'directory', 'academics', 'researchers', 'team', 'scholar',
            'expert', 'personnel', 'member'
        ]

        response = self.get_page(base_url)
        if not response:
            return []

        soup = BeautifulSoup(response.content, 'html.parser')
        faculty_links = []

        # Find all links
        for link in soup.find_all('a', href=True):
            href = link.get('href', '').lower()
            text = link.get_text().lower()

            # Check if link contains faculty-related keywords
            if any(keyword in href or keyword in text for keyword in faculty_keywords):
                full_url = urljoin(base_url, link['href'])
                if full_url not in faculty_links:
                    faculty_links.append(full_url)

        logger.info(f"Found {len(faculty_links)} potential faculty pages for {base_url}")
        return faculty_links[:10]  # Limit to first 10 faculty pages

    def scrape_generic_faculty_page(self, url, university_name):
        """Generic scraper for faculty pages"""
        response = self.get_page(url)
        if not response:
            return []

        soup = BeautifulSoup(response.content, 'html.parser')
        professors = []

        # Common patterns for professor listings
        # Look for common container elements
        containers = soup.find_all(['div', 'li', 'tr', 'article', 'section'],
                                   class_=re.compile(r'(faculty|staff|professor|people|member|person|profile)', re.I))

        if not containers:
            # Try to find all divs/sections that might contain people
            containers = soup.find_all(['div', 'section', 'article'])

        for container in containers:
            professor_data = self.extract_professor_info(container, university_name, url)
            if professor_data and professor_data['name']:
                professors.append(professor_data)

        # If no professors found with containers, try a different approach
        if not professors:
            professors = self.extract_from_tables(soup, university_name, url)

        logger.info(f"Extracted {len(professors)} professors from {url}")
        return professors

    def extract_professor_info(self, element, university_name, page_url):
        """Extract professor information from an HTML element"""
        name = None
        email = None
        position = None

        # Try to find name
        name_tags = element.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'strong', 'b', 'span', 'a'])
        for tag in name_tags[:3]:  # Check first 3 tags
            text = tag.get_text().strip()
            if text and len(text) < 100 and len(text) > 2:
                # Check if it looks like a name (not too long, not a sentence)
                if not re.search(r'[.!?]$', text):
                    name = text
                    break

        # Try to find email
        email_text = element.get_text()
        email = self.extract_email(email_text)

        # Also check for mailto links
        if not email:
            mailto_link = element.find('a', href=re.compile(r'mailto:', re.I))
            if mailto_link:
                email = mailto_link['href'].replace('mailto:', '').strip()

        # Try to find position/title
        position_keywords = ['professor', 'associate', 'assistant', 'lecturer',
                           'researcher', 'dean', 'director', 'chair', 'fellow', 'instructor']

        text_content = element.get_text().lower()
        for keyword in position_keywords:
            if keyword in text_content:
                # Try to extract the position line
                lines = element.get_text().split('\n')
                for line in lines:
                    if keyword in line.lower() and len(line) < 100:
                        position = line.strip()
                        break
                if position:
                    break

        return {
            'name': name,
            'email': email,
            'position': position if position else 'Not specified',
            'university': university_name,
            'source_url': page_url
        }

    def extract_from_tables(self, soup, university_name, page_url):
        """Extract professor info from HTML tables"""
        professors = []
        tables = soup.find_all('table')

        for table in tables:
            rows = table.find_all('tr')
            for row in rows[1:]:  # Skip header row
                cells = row.find_all(['td', 'th'])
                if len(cells) >= 2:
                    name = cells[0].get_text().strip()
                    email = self.extract_email(row.get_text())
                    position = cells[1].get_text().strip() if len(cells) > 1 else 'Not specified'

                    if name and len(name) < 100:
                        professors.append({
                            'name': name,
                            'email': email,
                            'position': position,
                            'university': university_name,
                            'source_url': page_url
                        })

        return professors

    def scrape_university(self, university_name, base_url):
        """Scrape all professor data from a university"""
        logger.info(f"\n{'='*60}")
        logger.info(f"Scraping {university_name}")
        logger.info(f"Base URL: {base_url}")
        logger.info(f"{'='*60}")

        # Find faculty pages
        faculty_pages = self.find_faculty_pages(base_url)

        if not faculty_pages:
            # Try scraping the main page
            logger.info(f"No faculty pages found, trying main page")
            faculty_pages = [base_url]

        # Scrape each faculty page
        for page_url in faculty_pages[:5]:  # Limit to first 5 pages per university
            logger.info(f"Scraping page: {page_url}")
            professors = self.scrape_generic_faculty_page(page_url, university_name)
            self.professors.extend(professors)
            time.sleep(2)  # Be respectful with delays

        logger.info(f"Total professors found for {university_name}: {len([p for p in self.professors if p['university'] == university_name])}")

    def save_to_excel(self, filename='chinese_professors_data.xlsx'):
        """Save all collected data to Excel"""
        if not self.professors:
            logger.warning("No professor data to save!")
            return

        # Remove duplicates based on name and university
        seen = set()
        unique_professors = []

        for prof in self.professors:
            key = (prof['name'], prof['university'])
            if key not in seen and prof['name']:
                seen.add(key)
                unique_professors.append(prof)

        df = pd.DataFrame(unique_professors)

        # Reorder columns
        columns = ['name', 'email', 'position', 'university', 'source_url']
        df = df[columns]

        # Save to Excel
        df.to_excel(filename, index=False, engine='openpyxl')
        logger.info(f"\n{'='*60}")
        logger.info(f"Data saved to {filename}")
        logger.info(f"Total unique professors: {len(unique_professors)}")
        logger.info(f"{'='*60}")

        return filename

def main():
    # University list with URLs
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

    # Create scraper instance
    scraper = UniversityScraper()

    # Scrape each university
    for university_name, url in universities:
        try:
            scraper.scrape_university(university_name, url)
        except Exception as e:
            logger.error(f"Error scraping {university_name}: {e}")
            continue

    # Save to Excel
    scraper.save_to_excel('chinese_professors_data.xlsx')

    print("\n" + "="*60)
    print("SCRAPING COMPLETED!")
    print(f"Total professors collected: {len(scraper.professors)}")
    print("Data saved to: chinese_professors_data.xlsx")
    print("="*60)

if __name__ == "__main__":
    main()
