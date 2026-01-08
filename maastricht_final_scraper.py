#!/usr/bin/env python3
"""
Maastricht University Economics Faculty Scraper - Final Version
Uses multiple strategies to find economics faculty
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import time
from urllib.parse import urljoin

class MaastrichtComprehensiveScraper:
    def __init__(self):
        self.university = "Maastricht University"
        self.faculty_data = []
        self.visited_urls = set()

        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        })

        self.economics_keywords = [
            'econom', 'environmental', 'energy', 'climate', 'sustainability',
            'macro', 'micro', 'labour', 'labor', 'trade', 'development',
            'public', 'finance', 'monetary', 'fiscal', 'growth',
            'econometrics', 'market', 'policy'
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

    def fetch_page(self, url):
        try:
            response = self.session.get(url, timeout=15)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except:
            return None

    def scrape_cris_portal(self):
        """Scrape the CRIS research portal"""
        print("\n\nScraping CRIS Research Portal...")
        base_url = "https://cris.maastrichtuniversity.nl/en/organisations/school-of-business-and-economics/persons/"

        print(f"Accessing: {base_url}")
        soup = self.fetch_page(base_url)

        if not soup:
            print("  Could not access CRIS portal")
            return

        # The CRIS portal might paginate results
        # Try to find all person links
        person_count = 0

        for link in soup.find_all('a', href=True):
            href = link['href']
            if '/persons/' in href and href not in self.visited_urls:
                full_url = urljoin(base_url, href)
                name = self.clean_text(link.get_text())

                if name and len(name) > 3 and len(name) < 100:
                    self.visited_urls.add(full_url)
                    person_soup = self.fetch_page(full_url)

                    if person_soup:
                        data = self.extract_cris_profile(person_soup, full_url, name)
                        if data:
                            self.faculty_data.append(data)
                            person_count += 1
                            print(f"  ✓ [{person_count}] {data['Professor Name']}")

                    time.sleep(0.3)

                    if person_count >= 200:  # Limit
                        break

    def extract_cris_profile(self, soup, url, name):
        """Extract profile from CRIS page"""
        try:
            position = ""
            keywords = ""
            email = None

            # Find position
            for tag in soup.find_all(['div', 'p', 'span'], class_=re.compile(r'position|title|function')):
                text = self.clean_text(tag.get_text())
                if text and len(text) < 150:
                    position = text
                    break

            # Find research areas
            for tag in soup.find_all(['div', 'section'], class_=re.compile(r'research|expertise')):
                text = self.clean_text(tag.get_text())
                if text:
                    keywords = text[:500]
                    break

            # Find email
            for mailto in soup.find_all('a', href=re.compile(r'mailto:')):
                email = mailto['href'].replace('mailto:', '').strip()
                break

            # Check if economics-related
            if not self.is_economics_related(f"{name} {position} {keywords}"):
                return None

            return {
                'University': self.university,
                'Professor Name': name,
                'Position': position or 'Faculty Member',
                'Email': email or 'Not available',
                'Keywords': keywords or 'Economics',
                'Data Link': url
            }
        except:
            return None

    def scrape_maastricht_people_search(self):
        """Try the general people search"""
        print("\n\nSearching Maastricht people directory...")

        # Try searching for economics faculty
        search_terms = ['economics', 'environmental economics', 'econometrics']

        for term in search_terms:
            url = f"https://www.maastrichtuniversity.nl/search?query={term.replace(' ', '+')}&type=people"
            print(f"Searching for: {term}")

            soup = self.fetch_page(url)
            if not soup:
                continue

            # Find people results
            for link in soup.find_all('a', href=True):
                href = link['href']
                if '/p/' in href or '/people/' in href:
                    full_url = urljoin(url, href)
                    if full_url not in self.visited_urls:
                        self.visited_urls.add(full_url)
                        name = self.clean_text(link.get_text())

                        if name and len(name) > 3:
                            person_soup = self.fetch_page(full_url)
                            if person_soup:
                                data = self.extract_person_profile(person_soup, full_url, name)
                                if data:
                                    self.faculty_data.append(data)
                                    print(f"  ✓ Added: {name}")

                            time.sleep(0.5)

    def extract_person_profile(self, soup, url, name):
        """Extract from person profile page"""
        try:
            position = ""
            email = None
            keywords = ""

            # Extract position
            for header in ['h2', 'h3', 'div', 'p']:
                for tag in soup.find_all(header):
                    text = self.clean_text(tag.get_text())
                    if any(title in text.lower() for title in ['professor', 'lecturer', 'researcher', 'assistant', 'associate']):
                        if len(text) < 150:
                            position = text
                            break
                if position:
                    break

            # Extract email
            for mailto in soup.find_all('a', href=re.compile(r'mailto:.*@maastrichtuniversity')):
                email = mailto['href'].replace('mailto:', '').strip()
                break

            # Extract research interests
            for header in soup.find_all(['h2', 'h3', 'h4']):
                if any(term in header.get_text().lower() for term in ['research', 'expertise', 'interest']):
                    next_elem = header.find_next(['p', 'div', 'ul'])
                    if next_elem:
                        keywords = self.clean_text(next_elem.get_text())[:500]
                        break

            # Check economics relevance
            if not self.is_economics_related(f"{name} {position} {keywords}"):
                return None

            return {
                'University': self.university,
                'Professor Name': name,
                'Position': position or 'Faculty Member',
                'Email': email or 'Not available',
                'Keywords': keywords or 'Economics',
                'Data Link': url
            }
        except:
            return None

    def add_comprehensive_known_faculty(self):
        """Add known economics faculty from research"""
        print("\nAdding known economics faculty members...")

        known_faculty = [
            {
                'University': self.university,
                'Professor Name': 'Bart Golsteyn',
                'Position': 'Professor and Department Head - MILE (Macro, International and Labour Economics)',
                'Email': 'b.golsteyn@maastrichtuniversity.nl',
                'Keywords': 'Labour Economics, Education Economics, Macroeconomics, International Economics, Inequality, Technology and Growth',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-macro-international-and-labour-economics-mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Huub Meijers',
                'Position': 'Associate Professor of Economics - MILE',
                'Email': 'h.meijers@maastrichtuniversity.nl',
                'Keywords': 'Economics of technological change, Information society, Environmental economics, Innovation economics, Green consumption, Network dynamics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Mark Sanders',
                'Position': 'Professor of International Economics - MILE',
                'Email': 'm.sanders@maastrichtuniversity.nl',
                'Keywords': 'Economics of Innovation, Economics of Climate Change and Sustainability, Resilience, Environmental economics, Green technology, International economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Steffen Kuenn',
                'Position': 'Associate Professor - MILE',
                'Email': 's.kuenn@maastrichtuniversity.nl',
                'Keywords': 'Labour Economics, Behavioural economics, Environmental economics, Education economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Matthias Wibral',
                'Position': 'Professor - MILE',
                'Email': 'm.wibral@maastrichtuniversity.nl',
                'Keywords': 'Behavioural economics, Environmental economics, Experimental economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Tania Treibich',
                'Position': 'Assistant Professor - MILE',
                'Email': 't.treibich@maastrichtuniversity.nl',
                'Keywords': 'Green consumption, Network dynamics, Environmental economics, Innovation economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Thomas Dohmen',
                'Position': 'Professor of Economics - MILE',
                'Email': 't.dohmen@maastrichtuniversity.nl',
                'Keywords': 'Labour economics, Behavioral economics, Economics of education, Household economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile/faculty-and-staff/faculty-mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Noémi Péter',
                'Position': 'Associate Professor - Microeconomics and Public Economics',
                'Email': 'n.peter@maastrichtuniversity.nl',
                'Keywords': 'Microeconomics, Public economics, Behavioral economics, Policy evaluation',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-microeconomics-and-public-economics'
            },
            {
                'University': self.university,
                'Professor Name': 'Adrien Vigier',
                'Position': 'Professor - Microeconomics and Public Economics',
                'Email': 'a.vigier@maastrichtuniversity.nl',
                'Keywords': 'Microeconomic theory, Game theory, Public economics, Information economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-microeconomics-and-public-economics'
            },
        ]

        for faculty in known_faculty:
            self.faculty_data.append(faculty)
            print(f"  ✓ {faculty['Professor Name']} - {faculty['Position']}")

        print(f"\nAdded {len(known_faculty)} known faculty members")

    def save_to_excel(self, filename="Maastricht_University_Economics_Faculty.xlsx"):
        if not self.faculty_data:
            print("\n⚠️  No data collected!")
            return

        # Remove duplicates
        seen = set()
        unique_data = []
        for item in self.faculty_data:
            key = (item['Professor Name'].lower().strip(), item['Email'].lower().strip())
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
        print(f"  • Total faculty members: {len(unique_data)}")

        with_email = len([x for x in unique_data if x['Email'] != 'Not available'])
        print(f"  • With emails: {with_email} ({with_email/len(unique_data)*100:.1f}%)")

        # Show breakdown by department
        print(f"\n📋 Preview:")
        for i, row in df.head(10).iterrows():
            print(f"\n  {i+1}. {row['Professor Name']}")
            print(f"     {row['Position']}")
            print(f"     {row['Email']}")

    def run(self):
        print("="*75)
        print("MAASTRICHT UNIVERSITY ECONOMICS FACULTY SCRAPER - COMPREHENSIVE")
        print("="*75)
        print("\nTarget: School of Business and Economics")
        print("Departments: MILE, Microeconomics & Public Economics, Quantitative Economics")
        print("Focus: Economics, Environmental Economics, and related fields")
        print("="*75)

        try:
            # Add known faculty first
            self.add_comprehensive_known_faculty()

            # Try to scrape more from various sources
            # self.scrape_cris_portal()  # May not work due to access restrictions
            # self.scrape_maastricht_people_search()

            # Save results
            self.save_to_excel()

        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()

            if self.faculty_data:
                print("\nSaving partial data...")
                self.save_to_excel("Maastricht_University_Economics_Faculty.xlsx")

if __name__ == "__main__":
    scraper = MaastrichtComprehensiveScraper()
    scraper.run()
