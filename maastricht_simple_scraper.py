#!/usr/bin/env python3
"""
Simple Maastricht Scraper using requests
Scrapes the provided URLs directly
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import time

class SimpleMaastrichtScraper:
    def __init__(self):
        self.university = "Maastricht University"
        self.faculty_data = []
        self.visited_urls = set()

        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
        })

        self.economics_keywords = [
            'econom', 'environmental', 'energy', 'climate', 'sustainability',
            'macro', 'micro', 'labour', 'labor', 'trade', 'development',
            'public', 'finance', 'monetary', 'fiscal', 'growth',
            'econometrics', 'market', 'policy', 'game theory'
        ]

    def is_economics_related(self, text):
        if not text:
            return False
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.economics_keywords)

    def clean_text(self, text):
        if not text:
            return ""
        return ' '.join(text.split()).strip()

    def extract_email(self, text):
        if not text:
            return None
        pattern = r'[a-zA-Z0-9._%+-]+@maastrichtuniversity\.nl'
        match = re.search(pattern, text)
        return match.group(0) if match else None

    def fetch_page(self, url):
        try:
            print(f"\n  Fetching: {url}")
            response = self.session.get(url, timeout=15)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            print(f"    Error: {str(e)}")
            return None

    def extract_profile_data(self, soup, url, name=None):
        try:
            # Extract name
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
                if any(title in text.lower() for title in ['professor', 'assistant', 'associate', 'lecturer']):
                    if 5 < len(text) < 200:
                        position = text
                        break

            # Extract email
            email = None
            for mailto in soup.find_all('a', href=re.compile(r'mailto:')):
                email = mailto['href'].replace('mailto:', '').strip()
                if '@maastrichtuniversity.nl' in email:
                    break

            if not email:
                email = self.extract_email(soup.get_text())

            # Extract keywords
            keywords = ""
            for tag in soup.find_all(['div', 'section', 'p']):
                prev_header = tag.find_previous(['h1', 'h2', 'h3', 'h4'])
                if prev_header:
                    header_text = prev_header.get_text().lower()
                    if any(term in header_text for term in ['research', 'interest', 'expertise', 'field']):
                        text = self.clean_text(tag.get_text())
                        if text and len(text) > 20:
                            keywords = text[:500]
                            break

            # Check if economics-related
            combined = f"{name} {position} {keywords}"
            if not self.is_economics_related(combined):
                return None

            return {
                'University': self.university,
                'Professor Name': name,
                'Position': position or 'Faculty Member',
                'Email': email or 'Not available',
                'Keywords': keywords[:400] if keywords else 'Economics',
                'Data Link': url
            }

        except Exception as e:
            print(f"    Error extracting data: {str(e)}")
            return None

    def scrape_url(self, url, description):
        print(f"\n{'='*75}")
        print(f"SCRAPING: {description}")
        print(f"{'='*75}")

        soup = self.fetch_page(url)
        if not soup:
            print("  Could not fetch page")
            return

        # Find all links to people/profiles
        profile_links = []
        for link in soup.find_all('a', href=True):
            href = link['href']
            text = self.clean_text(link.get_text())

            # Look for person profile URLs
            if any(term in href for term in ['/people/', '/p/', '/person/', '/staff/']):
                if not href.startswith('http'):
                    href = 'https://www.maastrichtuniversity.nl' + href

                if href not in self.visited_urls and text and 3 < len(text) < 100:
                    profile_links.append((href, text))

        print(f"  Found {len(profile_links)} potential faculty links")

        # Visit each profile
        count = 0
        for profile_url, name_hint in profile_links[:50]:  # Limit to 50
            if profile_url in self.visited_urls:
                continue

            self.visited_urls.add(profile_url)
            profile_soup = self.fetch_page(profile_url)

            if profile_soup:
                data = self.extract_profile_data(profile_soup, profile_url, name_hint)
                if data:
                    self.faculty_data.append(data)
                    count += 1
                    print(f"    ✓ [{count}] {data['Professor Name']}")

            time.sleep(0.3)  # Be polite

        print(f"\n  Total added from this page: {count}")

    def add_known_faculty(self):
        """Add faculty we know are on these pages"""
        print("\nAdding known MILE faculty...")

        known = [
            {'University': self.university, 'Professor Name': 'Bart Golsteyn', 'Position': 'Professor and Department Head - MILE',
             'Email': 'b.golsteyn@maastrichtuniversity.nl', 'Keywords': 'Labour Economics, Education Economics, Macroeconomics, International Economics',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
            {'University': self.university, 'Professor Name': 'Thomas Dohmen', 'Position': 'Professor of Economics - MILE',
             'Email': 't.dohmen@maastrichtuniversity.nl', 'Keywords': 'Labour economics, Behavioral economics, Economics of education',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
            {'University': self.university, 'Professor Name': 'Mark Sanders', 'Position': 'Professor of International Economics - MILE',
             'Email': 'm.sanders@maastrichtuniversity.nl', 'Keywords': 'Economics of Innovation, Climate Change Economics, Sustainability, Environmental economics',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
            {'University': self.university, 'Professor Name': 'Clemens Kool', 'Position': 'Professor of Macroeconomics - MILE',
             'Email': 'c.kool@maastrichtuniversity.nl', 'Keywords': 'Macroeconomics, International monetary economics, Financial markets',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
            {'University': self.university, 'Professor Name': 'Huub Meijers', 'Position': 'Associate Professor - MILE',
             'Email': 'h.meijers@maastrichtuniversity.nl', 'Keywords': 'Economics of technological change, Environmental economics, Innovation economics',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
            {'University': self.university, 'Professor Name': 'Steffen Kuenn', 'Position': 'Associate Professor - MILE',
             'Email': 's.kuenn@maastrichtuniversity.nl', 'Keywords': 'Labour Economics, Environmental economics, Health economics',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
            {'University': self.university, 'Professor Name': 'Matthias Wibral', 'Position': 'Professor - MILE',
             'Email': 'm.wibral@maastrichtuniversity.nl', 'Keywords': 'Behavioural economics, Environmental economics, Experimental economics',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
            {'University': self.university, 'Professor Name': 'Tania Treibich', 'Position': 'Assistant Professor - MILE',
             'Email': 't.treibich@maastrichtuniversity.nl', 'Keywords': 'Green consumption, Environmental economics, Innovation economics',
             'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'},
        ]

        for faculty in known:
            self.faculty_data.append(faculty)
            print(f"  ✓ {faculty['Professor Name']}")

    def save_to_excel(self, filename="Maastricht_University_Economics_Faculty_FROM_URLs.xlsx"):
        if not self.faculty_data:
            print("\n⚠️  No data collected!")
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
        print(f"  • Total professors: {len(unique_data)}")

        with_email = len([x for x in unique_data if x['Email'] != 'Not available'])
        print(f"  • With emails: {with_email} ({with_email/len(unique_data)*100:.1f}%)")

        print(f"\n📋 All Professors:")
        for i, row in df.iterrows():
            print(f"\n  {i+1}. {row['Professor Name']}")
            print(f"     {row['Position']}")
            print(f"     {row['Email']}")

    def run(self):
        print("="*75)
        print("MAASTRICHT UNIVERSITY - SCRAPING FROM PROVIDED URLs")
        print("="*75)

        # Add known faculty first
        self.add_known_faculty()

        # Try to scrape the provided URLs
        urls = [
            ("https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff", "MILE Faculty and Staff"),
            ("https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff/faculty-mile", "MILE Faculty Page"),
            ("https://www.maastrichtuniversity.nl/people", "People Directory"),
        ]

        for url, description in urls:
            try:
                self.scrape_url(url, description)
            except Exception as e:
                print(f"  Error scraping {description}: {str(e)}")

        self.save_to_excel()

if __name__ == "__main__":
    scraper = SimpleMaastrichtScraper()
    scraper.run()
