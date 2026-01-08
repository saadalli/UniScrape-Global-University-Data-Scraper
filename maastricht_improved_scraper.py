#!/usr/bin/env python3
"""
Maastricht University Economics Faculty Scraper - Improved Version
Uses requests + BeautifulSoup for faster, more reliable scraping
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import time
from urllib.parse import urljoin, urlparse

class MaastrichtEconomicsScraper:
    def __init__(self):
        self.university = "Maastricht University"
        self.faculty_data = []
        self.visited_urls = set()

        # Setup session with headers
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
        })

        # Economics keywords for filtering
        self.economics_keywords = [
            'econom', 'environmental', 'energy', 'climate', 'sustainability',
            'macro', 'micro', 'labour', 'labor', 'trade', 'development',
            'public', 'finance', 'monetary', 'fiscal', 'growth', 'inequality',
            'education economics', 'health economics', 'behavioral', 'behavioural',
            'quantitative', 'econometrics', 'market', 'policy'
        ]

    def is_economics_related(self, text):
        """Check if text contains economics-related keywords"""
        if not text:
            return False
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.economics_keywords)

    def extract_email(self, text):
        """Extract email from text"""
        if not text:
            return None
        email_pattern = r'[a-zA-Z0-9._%+-]+@maastrichtuniversity\.nl'
        match = re.search(email_pattern, text)
        return match.group(0) if match else None

    def clean_text(self, text):
        """Clean and normalize text"""
        if not text:
            return ""
        return ' '.join(text.split()).strip()

    def fetch_page(self, url):
        """Fetch page content with error handling"""
        try:
            print(f"  Fetching: {url[:80]}...")
            response = self.session.get(url, timeout=15)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            print(f"    Error: {str(e)}")
            return None

    def extract_profile_data(self, soup, url, name=None):
        """Extract data from a faculty profile page"""
        try:
            # Extract name if not provided
            if not name:
                name_tag = soup.find('h1')
                if name_tag:
                    name = self.clean_text(name_tag.get_text())

            if not name or len(name) < 3:
                return None

            # Extract position/title
            position = ""
            for tag in soup.find_all(['h2', 'h3', 'div', 'p', 'span'], class_=re.compile(r'position|title|function|role', re.I)):
                text = self.clean_text(tag.get_text())
                if text and len(text) < 150:
                    position = text
                    break

            # If no position found, look for common position words
            if not position:
                full_text = soup.get_text()
                for line in full_text.split('\n'):
                    line = line.strip()
                    if any(title in line.lower() for title in ['professor', 'assistant', 'associate', 'lecturer', 'researcher']):
                        if len(line) < 150:
                            position = line
                            break

            # Extract email
            email = None
            # Look for mailto links
            for mailto in soup.find_all('a', href=re.compile(r'mailto:')):
                email = mailto['href'].replace('mailto:', '').strip()
                break

            # If no mailto found, search text
            if not email:
                email = self.extract_email(soup.get_text())

            # Extract research interests/keywords
            keywords = ""

            # Look for research sections
            for tag in soup.find_all(['div', 'section', 'p'], class_=re.compile(r'research|interest|expertise|field', re.I)):
                text = self.clean_text(tag.get_text())
                if text and len(text) > 20:
                    keywords = text[:400]
                    break

            # If no research section, look for keywords in text
            if not keywords:
                for header in soup.find_all(['h2', 'h3', 'h4']):
                    header_text = header.get_text().lower()
                    if any(term in header_text for term in ['research', 'interest', 'expertise', 'field']):
                        next_elem = header.find_next(['p', 'div', 'ul'])
                        if next_elem:
                            keywords = self.clean_text(next_elem.get_text())[:400]
                            break

            # Check if economics-related
            combined_text = f"{name} {position} {keywords}"
            if not self.is_economics_related(combined_text):
                return None

            return {
                'University': self.university,
                'Professor Name': name,
                'Position': position or 'Faculty Member',
                'Email': email or 'Not available',
                'Keywords': keywords or 'Economics',
                'Data Link': url
            }

        except Exception as e:
            print(f"    Error extracting data: {str(e)}")
            return None

    def scrape_people_directory(self, url):
        """Scrape a people/staff directory page"""
        print(f"\nScraping directory: {url}")

        soup = self.fetch_page(url)
        if not soup:
            return []

        profile_urls = []

        # Find all profile links
        for link in soup.find_all('a', href=True):
            href = link['href']

            # Look for person/people/staff/profile URLs
            if any(term in href.lower() for term in ['/people/', '/person/', '/staff/', '/profile/', 'p/']):
                full_url = urljoin(url, href)

                # Skip if already visited
                if full_url in self.visited_urls:
                    continue

                # Get the link text (might be the name)
                link_text = self.clean_text(link.get_text())

                # Check if it looks like a person's name or if parent element has person info
                if link_text and len(link_text) > 3:
                    profile_urls.append((full_url, link_text))

        print(f"  Found {len(profile_urls)} potential profiles")

        # Visit each profile
        count = 0
        for profile_url, name_hint in profile_urls[:100]:  # Limit to 100 profiles
            if profile_url in self.visited_urls:
                continue

            self.visited_urls.add(profile_url)
            soup = self.fetch_page(profile_url)

            if soup:
                data = self.extract_profile_data(soup, profile_url, name_hint)
                if data:
                    self.faculty_data.append(data)
                    count += 1
                    print(f"    ✓ [{count}] Added: {data['Professor Name']}")

            time.sleep(0.5)  # Be polite

        return profile_urls

    def search_staff_pages(self):
        """Try to find and scrape staff directory pages"""

        # List of potential staff/people page URLs to try
        urls_to_try = [
            "https://www.maastrichtuniversity.nl/about-um/faculties/school-business-and-economics/organisation-and-staff",
            "https://www.maastrichtuniversity.nl/research/professors/professors-school-business-and-economics",
            "https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff/faculty-mile",
            "https://www.maastrichtuniversity.nl/research/department-macro-international-and-labour-economics-mile",
            "https://www.maastrichtuniversity.nl/research/department-microeconomics-and-public-economics",
            "https://www.maastrichtuniversity.nl/research/department-quantitative-economics",
            "https://www.maastrichtuniversity.nl/about-um/people",
        ]

        for url in urls_to_try:
            self.scrape_people_directory(url)
            time.sleep(1)

    def manual_add_known_faculty(self):
        """Add known faculty members from search results"""
        known_faculty = [
            {
                'University': self.university,
                'Professor Name': 'Bart Golsteyn',
                'Position': 'Professor and Department Head - MILE',
                'Email': 'Not available',
                'Keywords': 'Labour Economics, Education Economics, Macroeconomics, International Economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-macro-international-and-labour-economics-mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Huub Meijers',
                'Position': 'Associate Professor of Economics',
                'Email': 'Not available',
                'Keywords': 'Economics of technological change, Information society, Environmental economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Mark Sanders',
                'Position': 'Professor',
                'Email': 'Not available',
                'Keywords': 'Economics of Innovation, Climate Change Economics, Sustainability, Resilience, Environmental Economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
        ]

        print("\n\nAdding known faculty members...")
        for faculty in known_faculty:
            self.faculty_data.append(faculty)
            print(f"  ✓ Added: {faculty['Professor Name']}")

    def save_to_excel(self, filename="Maastricht_University_Economics_Faculty.xlsx"):
        """Save results to Excel"""
        if not self.faculty_data:
            print("\n⚠️  No data collected!")
            return

        # Remove duplicates
        seen = set()
        unique_data = []
        for item in self.faculty_data:
            key = (item['Professor Name'].lower(), item['Email'])
            if key not in seen:
                seen.add(key)
                unique_data.append(item)

        df = pd.DataFrame(unique_data)
        df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]

        df.to_excel(filename, index=False, engine='openpyxl')

        print(f"\n{'='*70}")
        print(f"✅ SUCCESS! Data saved to: {filename}")
        print(f"{'='*70}")
        print(f"\nTotal professors found: {len(unique_data)}")
        print(f"\nColumns: {', '.join(df.columns)}")

        with_email = len([x for x in unique_data if x['Email'] != 'Not available'])
        print(f"\n📊 Statistics:")
        print(f"  - Total faculty: {len(unique_data)}")
        print(f"  - With emails: {with_email} ({with_email/len(unique_data)*100:.1f}%)")

        print(f"\n📋 Sample entries:")
        for i, row in df.head(5).iterrows():
            print(f"\n  {i+1}. {row['Professor Name']}")
            print(f"     Position: {row['Position']}")
            print(f"     Email: {row['Email']}")

    def run(self):
        """Main execution"""
        print("="*70)
        print("MAASTRICHT UNIVERSITY ECONOMICS FACULTY SCRAPER")
        print("="*70)
        print("\nTarget: School of Business and Economics")
        print("Focus: Economics, Environmental Economics, and related fields")
        print("="*70)

        try:
            # First add known faculty
            self.manual_add_known_faculty()

            # Then try to scrape more
            self.search_staff_pages()

            # Save results
            self.save_to_excel()

        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()

            # Try to save whatever we got
            if self.faculty_data:
                print("\nAttempting to save partial data...")
                self.save_to_excel("Maastricht_University_Economics_Faculty_PARTIAL.xlsx")

if __name__ == "__main__":
    scraper = MaastrichtEconomicsScraper()
    scraper.run()
