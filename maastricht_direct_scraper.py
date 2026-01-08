#!/usr/bin/env python3
"""
Maastricht University Direct URL Scraper
Scrapes the exact URLs provided by the user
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

class MaastrichtDirectScraper:
    def __init__(self):
        self.university = "Maastricht University"
        self.faculty_data = []
        self.driver = None
        self.visited_profiles = set()

        # Economics-related keywords
        self.economics_keywords = [
            'econom', 'environmental', 'energy', 'climate', 'sustainability',
            'macro', 'micro', 'labour', 'labor', 'trade', 'development',
            'public', 'finance', 'monetary', 'fiscal', 'growth', 'inequality',
            'behavioral', 'behavioural', 'quantitative', 'econometrics',
            'market', 'policy', 'game theory', 'mathematical economics'
        ]

    def setup_driver(self):
        """Setup Chrome WebDriver"""
        print("Setting up Chrome WebDriver...")
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36')

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        print("✓ WebDriver ready!\n")

    def is_economics_related(self, text):
        """Check if text is economics-related"""
        if not text:
            return False
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.economics_keywords)

    def extract_email(self, soup, text=None):
        """Extract email from soup or text"""
        # Try mailto links first
        for mailto in soup.find_all('a', href=re.compile(r'mailto:')):
            email = mailto['href'].replace('mailto:', '').strip()
            if '@maastrichtuniversity.nl' in email:
                return email

        # Search in text
        if text:
            email_pattern = r'[a-zA-Z0-9._%+-]+@maastrichtuniversity\.nl'
            match = re.search(email_pattern, text)
            if match:
                return match.group(0)

        return None

    def clean_text(self, text):
        """Clean and normalize text"""
        if not text:
            return ""
        return ' '.join(text.split()).strip()

    def scrape_profile_page(self, url, name_hint=None):
        """Scrape an individual faculty profile page"""
        if url in self.visited_profiles:
            return None

        self.visited_profiles.add(url)

        try:
            print(f"  → Visiting: {url[:80]}...")
            self.driver.get(url)
            time.sleep(2)

            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            # Extract name
            name = name_hint
            if not name:
                h1 = soup.find('h1')
                if h1:
                    name = self.clean_text(h1.get_text())

            if not name or len(name) < 3:
                return None

            # Extract position
            position = ""
            for tag in soup.find_all(['h2', 'h3', 'p', 'div', 'span']):
                text = self.clean_text(tag.get_text())
                if any(title in text.lower() for title in ['professor', 'assistant', 'associate', 'lecturer', 'researcher', 'phd']):
                    if len(text) < 200 and len(text) > 5:
                        position = text
                        break

            # Extract email
            email = self.extract_email(soup, soup.get_text())

            # Extract research interests/keywords
            keywords = ""

            # Look for research sections
            for tag in soup.find_all(['div', 'section', 'p', 'ul']):
                # Check if this section is about research
                prev_header = tag.find_previous(['h1', 'h2', 'h3', 'h4'])
                if prev_header:
                    header_text = prev_header.get_text().lower()
                    if any(term in header_text for term in ['research', 'interest', 'expertise', 'field', 'area']):
                        text = self.clean_text(tag.get_text())
                        if text and len(text) > 20:
                            keywords = text[:500]
                            break

            # If no keywords found, try to extract from broader context
            if not keywords:
                page_text = soup.get_text()
                # Look for economics-related keywords
                for keyword in self.economics_keywords[:10]:  # Use top keywords
                    if keyword in page_text.lower():
                        idx = page_text.lower().find(keyword)
                        keywords = page_text[max(0, idx-50):idx+250].strip()
                        break

            # Check if economics-related
            combined = f"{name} {position} {keywords}"
            if not self.is_economics_related(combined):
                print(f"    ✗ Not economics-related: {name}")
                return None

            faculty_info = {
                'University': self.university,
                'Professor Name': name,
                'Position': position or 'Faculty Member',
                'Email': email or 'Not available',
                'Keywords': keywords[:400] if keywords else 'Economics',
                'Data Link': url
            }

            print(f"    ✓ Added: {name}")
            return faculty_info

        except Exception as e:
            print(f"    ✗ Error: {str(e)}")
            return None

    def scrape_mile_faculty_staff(self):
        """Scrape MILE faculty and staff page"""
        url = "https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff"
        print(f"\n{'='*75}")
        print(f"SCRAPING: MILE Faculty and Staff")
        print(f"URL: {url}")
        print(f"{'='*75}\n")

        try:
            self.driver.get(url)
            time.sleep(3)

            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            # Find all links that might be profile pages
            profile_links = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                text = self.clean_text(link.get_text())

                # Look for person profile links
                if any(term in href for term in ['/people/', '/p/', '/person/', 'staff']):
                    if not href.startswith('http'):
                        href = 'https://www.maastrichtuniversity.nl' + href
                    if text and len(text) > 3 and len(text) < 100:
                        profile_links.append((href, text))

            print(f"Found {len(profile_links)} potential faculty links\n")

            # Visit each profile
            for profile_url, name_hint in profile_links[:50]:
                data = self.scrape_profile_page(profile_url, name_hint)
                if data:
                    self.faculty_data.append(data)
                time.sleep(0.5)

        except Exception as e:
            print(f"Error scraping MILE faculty/staff: {str(e)}")

    def scrape_mile_faculty_page(self):
        """Scrape MILE faculty-mile specific page"""
        url = "https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff/faculty-mile"
        print(f"\n{'='*75}")
        print(f"SCRAPING: MILE Faculty Specific Page")
        print(f"URL: {url}")
        print(f"{'='*75}\n")

        try:
            self.driver.get(url)
            time.sleep(3)

            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            # Look for faculty names and links
            profile_links = []

            # Try different approaches to find faculty
            # Approach 1: Find all person links
            for link in soup.find_all('a', href=True):
                href = link['href']
                text = self.clean_text(link.get_text())

                if any(term in href for term in ['/people/', '/p/', '/person/']):
                    if not href.startswith('http'):
                        href = 'https://www.maastrichtuniversity.nl' + href
                    if text and len(text) > 3:
                        profile_links.append((href, text))

            # Approach 2: Look for faculty listings in structured format
            for item in soup.find_all(['li', 'div', 'article']):
                links = item.find_all('a', href=True)
                for link in links:
                    href = link['href']
                    text = self.clean_text(link.get_text())
                    if text and len(text) > 3 and len(text) < 100:
                        if any(indicator in text.lower() for indicator in ['prof', 'dr.', 'dr ']):
                            if not href.startswith('http'):
                                href = 'https://www.maastrichtuniversity.nl' + href
                            profile_links.append((href, text))

            print(f"Found {len(profile_links)} faculty links\n")

            # Visit each profile
            for profile_url, name_hint in profile_links[:50]:
                data = self.scrape_profile_page(profile_url, name_hint)
                if data:
                    self.faculty_data.append(data)
                time.sleep(0.5)

        except Exception as e:
            print(f"Error scraping MILE faculty page: {str(e)}")

    def scrape_people_directory(self):
        """Scrape general people directory"""
        url = "https://www.maastrichtuniversity.nl/people"
        print(f"\n{'='*75}")
        print(f"SCRAPING: Maastricht People Directory")
        print(f"URL: {url}")
        print(f"{'='*75}\n")

        try:
            self.driver.get(url)
            time.sleep(3)

            # Try to search for economics
            try:
                # Look for search box
                search_box = self.driver.find_element(By.CSS_SELECTOR, 'input[type="search"], input[type="text"]')
                search_box.send_keys("economics")
                time.sleep(2)

                # Try to find and click search button
                search_btn = self.driver.find_element(By.CSS_SELECTOR, 'button[type="submit"], input[type="submit"]')
                search_btn.click()
                time.sleep(3)
            except:
                print("  (Could not use search, browsing all)")

            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            # Find all person links
            profile_links = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                text = self.clean_text(link.get_text())

                if '/p/' in href or '/people/' in href or '/person/' in href:
                    if not href.startswith('http'):
                        href = 'https://www.maastrichtuniversity.nl' + href
                    if text and len(text) > 3:
                        profile_links.append((href, text))

            print(f"Found {len(profile_links)} people links\n")

            # Visit each profile
            for profile_url, name_hint in profile_links[:100]:
                data = self.scrape_profile_page(profile_url, name_hint)
                if data:
                    self.faculty_data.append(data)
                time.sleep(0.5)

        except Exception as e:
            print(f"Error scraping people directory: {str(e)}")

    def save_to_excel(self, filename="Maastricht_University_Economics_Faculty_SCRAPED.xlsx"):
        """Save results to Excel"""
        if not self.faculty_data:
            print("\n⚠️  No faculty data collected!")
            return

        # Remove duplicates
        seen = set()
        unique_data = []
        for item in self.faculty_data:
            key = (item['Professor Name'].lower().strip(), item['Email'])
            if key not in seen:
                seen.add(key)
                unique_data.append(item)

        df = pd.DataFrame(unique_data)
        df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]

        df.to_excel(filename, index=False, engine='openpyxl')

        print(f"\n{'='*75}")
        print(f"✅ SUCCESS! Data saved to: {filename}")
        print(f"{'='*75}")
        print(f"\n📊 Statistics:")
        print(f"  • Total professors scraped: {len(unique_data)}")

        with_email = len([x for x in unique_data if x['Email'] != 'Not available'])
        print(f"  • With emails: {with_email} ({with_email/len(unique_data)*100:.1f}%)")

        print(f"\n📋 Sample entries:")
        for i, row in df.head(10).iterrows():
            print(f"\n  {i+1}. {row['Professor Name']}")
            print(f"     {row['Position']}")
            print(f"     {row['Email']}")

    def run(self):
        """Main execution"""
        print("="*75)
        print("MAASTRICHT UNIVERSITY ECONOMICS FACULTY - DIRECT URL SCRAPER")
        print("="*75)
        print("\nScraping from provided URLs:")
        print("  1. https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff")
        print("  2. https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff/faculty-mile")
        print("  3. https://www.maastrichtuniversity.nl/people")
        print("="*75)

        try:
            self.setup_driver()

            # Scrape all three URLs
            self.scrape_mile_faculty_staff()
            self.scrape_mile_faculty_page()
            self.scrape_people_directory()

            # Save results
            self.save_to_excel()

        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()

            # Try to save partial data
            if self.faculty_data:
                print("\nSaving partial data...")
                self.save_to_excel("Maastricht_University_Economics_Faculty_PARTIAL.xlsx")

        finally:
            if self.driver:
                self.driver.quit()
                print("\n✓ Browser closed")

if __name__ == "__main__":
    scraper = MaastrichtDirectScraper()
    scraper.run()
