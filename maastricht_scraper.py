#!/usr/bin/env python3
"""
Maastricht University Economics Faculty Scraper
Extracts faculty data from School of Business and Economics
Focuses on Economics, Environmental Economics, and related fields
"""

import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import re

class MaastrichtScraper:
    def __init__(self):
        self.university = "Maastricht University"
        self.faculty_data = []
        self.driver = None

        # Keywords to filter for economics-related faculty
        self.economics_keywords = [
            'econom', 'environmental', 'energy', 'climate', 'sustainability',
            'macro', 'micro', 'labour', 'labor', 'international trade',
            'development', 'public', 'finance', 'monetary', 'fiscal',
            'growth', 'inequality', 'education economics', 'health economics',
            'behavioral', 'behavioural', 'quantitative', 'econometrics'
        ]

    def setup_driver(self):
        """Initialize Chrome WebDriver with options"""
        print("Setting up Chrome WebDriver...")
        chrome_options = Options()
        chrome_options.add_argument('--headless')  # Run in background
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        print("WebDriver ready!")

    def is_economics_related(self, text):
        """Check if text contains economics-related keywords"""
        if not text:
            return False
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.economics_keywords)

    def extract_email(self, text):
        """Extract email from text using regex"""
        if not text:
            return None
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(email_pattern, text)
        return match.group(0) if match else None

    def scrape_department_page(self, url, department_name):
        """Scrape a specific department page for faculty"""
        print(f"\nScraping {department_name}...")
        print(f"URL: {url}")

        try:
            self.driver.get(url)
            time.sleep(3)  # Wait for page to load

            # Try to find and click "Faculty and Staff" or "People" link
            try:
                people_links = self.driver.find_elements(By.PARTIAL_LINK_TEXT, "Faculty")
                if not people_links:
                    people_links = self.driver.find_elements(By.PARTIAL_LINK_TEXT, "Staff")
                if not people_links:
                    people_links = self.driver.find_elements(By.PARTIAL_LINK_TEXT, "People")

                if people_links:
                    people_links[0].click()
                    time.sleep(3)
            except:
                pass

            # Get page source and parse
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            # Find all links that might be profile pages
            profile_links = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                # Look for profile pages
                if any(keyword in href.lower() for keyword in ['/people/', '/staff/', '/person/', '/profile/']):
                    if not href.startswith('http'):
                        href = 'https://www.maastrichtuniversity.nl' + href
                    profile_links.append((href, link.get_text(strip=True)))

            print(f"Found {len(profile_links)} potential profile links")

            # Visit each profile page
            for profile_url, name in profile_links[:50]:  # Limit to first 50
                if name and len(name) > 3:  # Skip empty or very short names
                    self.scrape_profile_page(profile_url, name, department_name)

        except Exception as e:
            print(f"Error scraping {department_name}: {str(e)}")

    def scrape_profile_page(self, url, name, department):
        """Scrape individual faculty profile page"""
        try:
            self.driver.get(url)
            time.sleep(2)

            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            # Extract information
            position = ""
            email = ""
            keywords = ""

            # Find position/title
            for tag in soup.find_all(['h2', 'h3', 'p', 'span']):
                text = tag.get_text(strip=True)
                if any(title in text.lower() for title in ['professor', 'assistant', 'associate', 'lecturer', 'researcher', 'phd']):
                    if len(text) < 100:  # Avoid long paragraphs
                        position = text
                        break

            # Find email
            email_text = soup.get_text()
            email = self.extract_email(email_text)

            # Find research interests/keywords
            for tag in soup.find_all(['p', 'div', 'li']):
                text = tag.get_text(strip=True)
                if any(keyword in text.lower() for keyword in ['research interest', 'research area', 'expertise', 'field']):
                    keywords = text[:500]  # Limit length
                    break

            # If no keywords found, look for any economics-related text
            if not keywords:
                full_text = soup.get_text()
                if self.is_economics_related(full_text):
                    # Extract a snippet with economics keywords
                    for keyword in self.economics_keywords:
                        if keyword in full_text.lower():
                            idx = full_text.lower().find(keyword)
                            keywords = full_text[max(0, idx-100):idx+200].strip()
                            break

            # Only add if economics-related
            if self.is_economics_related(position + " " + keywords + " " + department):
                faculty_info = {
                    'University': self.university,
                    'Professor Name': name,
                    'Position': position or department,
                    'Email': email or 'Not available',
                    'Keywords': keywords[:300] if keywords else department,  # Limit length
                    'Data Link': url
                }

                self.faculty_data.append(faculty_info)
                print(f"  ✓ Added: {name} - {position}")

        except Exception as e:
            print(f"  ✗ Error scraping profile {name}: {str(e)}")

    def scrape_professors_page(self):
        """Scrape the main professors page"""
        url = "https://www.maastrichtuniversity.nl/research/professors/professors-school-business-and-economics"
        print(f"\nScraping main professors page...")
        print(f"URL: {url}")

        try:
            self.driver.get(url)
            time.sleep(4)

            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            # Find all professor entries
            professors = []

            # Look for various possible HTML structures
            for element in soup.find_all(['div', 'li', 'article']):
                # Look for name and profile link
                links = element.find_all('a', href=True)
                for link in links:
                    href = link['href']
                    name = link.get_text(strip=True)

                    if name and len(name) > 3 and len(name) < 100:
                        if not href.startswith('http'):
                            href = 'https://www.maastrichtuniversity.nl' + href

                        # Get surrounding text for position/keywords
                        context = element.get_text(strip=True)

                        if self.is_economics_related(context) or 'econom' in href.lower():
                            professors.append((href, name, context))

            print(f"Found {len(professors)} professors")

            # Visit each profile
            for profile_url, name, context in professors[:100]:  # Limit to first 100
                self.scrape_profile_page(profile_url, name, "School of Business and Economics")

        except Exception as e:
            print(f"Error scraping professors page: {str(e)}")

    def scrape_all_departments(self):
        """Scrape all economics departments"""
        departments = [
            ("https://www.maastrichtuniversity.nl/research/department-macro-international-and-labour-economics-mile",
             "MILE - Macro, International and Labour Economics"),
            ("https://www.maastrichtuniversity.nl/research/department-microeconomics-and-public-economics",
             "Microeconomics and Public Economics"),
            ("https://www.maastrichtuniversity.nl/research/department-quantitative-economics",
             "Quantitative Economics"),
            ("https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff/faculty-mile",
             "MILE Faculty"),
        ]

        for url, name in departments:
            self.scrape_department_page(url, name)
            time.sleep(2)

        # Also scrape the main professors page
        self.scrape_professors_page()

    def save_to_excel(self, filename="Maastricht_University_Economics_Faculty.xlsx"):
        """Save faculty data to Excel file"""
        if not self.faculty_data:
            print("\n⚠️  No faculty data collected!")
            return

        # Remove duplicates based on name and email
        seen = set()
        unique_data = []
        for item in self.faculty_data:
            key = (item['Professor Name'], item['Email'])
            if key not in seen:
                seen.add(key)
                unique_data.append(item)

        df = pd.DataFrame(unique_data)

        # Reorder columns
        df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]

        # Save to Excel
        df.to_excel(filename, index=False, engine='openpyxl')

        print(f"\n{'='*60}")
        print(f"✓ SUCCESS! Data saved to: {filename}")
        print(f"{'='*60}")
        print(f"Total professors found: {len(unique_data)}")
        print(f"\nColumns:")
        for col in df.columns:
            print(f"  - {col}")

        # Show sample
        print(f"\nSample entries:")
        print(df.head(3).to_string(index=False))

        # Statistics
        with_email = len([x for x in unique_data if x['Email'] != 'Not available'])
        print(f"\n📊 Statistics:")
        print(f"  - Professors with emails: {with_email}/{len(unique_data)} ({with_email/len(unique_data)*100:.1f}%)")

    def run(self):
        """Main execution"""
        try:
            print("="*60)
            print("MAASTRICHT UNIVERSITY ECONOMICS FACULTY SCRAPER")
            print("="*60)

            self.setup_driver()
            self.scrape_all_departments()
            self.save_to_excel()

        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            raise
        finally:
            if self.driver:
                self.driver.quit()
                print("\n✓ Browser closed")

if __name__ == "__main__":
    scraper = MaastrichtScraper()
    scraper.run()
