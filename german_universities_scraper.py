#!/usr/bin/env python3
"""
German Universities Economics Faculty Scraper
Scrapes: Hamburg, Cologne, Mannheim
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import time
from urllib.parse import urljoin

class GermanUniversitiesScraper:
    def __init__(self):
        self.all_faculty = []
        self.visited_urls = set()

        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9,de;q=0.8',
        })

        self.economics_keywords = [
            'econom', 'environmental', 'energy', 'climate', 'sustainability',
            'macro', 'micro', 'labour', 'labor', 'trade', 'development',
            'public', 'finance', 'monetary', 'fiscal', 'growth',
            'econometrics', 'market', 'policy', 'game theory', 'ökonom'
        ]

    def is_economics_related(self, text):
        if not text:
            return True  # Include all from economics departments
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.economics_keywords)

    def clean_text(self, text):
        if not text:
            return ""
        return ' '.join(text.split()).strip()

    def extract_email(self, soup, text=None):
        """Extract email from soup or text"""
        # Try mailto links
        for mailto in soup.find_all('a', href=re.compile(r'mailto:')):
            email = mailto['href'].replace('mailto:', '').strip()
            if '@' in email and len(email) > 5:
                return email

        # Try text search
        if text:
            email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
            match = re.search(email_pattern, text)
            if match:
                return match.group(0)

        # Search in full page text
        page_text = soup.get_text()
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(email_pattern, page_text)
        if match:
            return match.group(0)

        return None

    def fetch_page(self, url):
        """Fetch page with error handling"""
        try:
            print(f"  → Fetching: {url[:80]}...")
            response = self.session.get(url, timeout=15)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            print(f"    ✗ Error: {str(e)}")
            return None

    def scrape_profile_page(self, url, name, university):
        """Scrape individual profile page"""
        if url in self.visited_urls:
            return None

        self.visited_urls.add(url)

        soup = self.fetch_page(url)
        if not soup:
            return None

        try:
            # Extract position
            position = ""
            for tag in soup.find_all(['h2', 'h3', 'h4', 'p', 'div', 'span']):
                text = self.clean_text(tag.get_text())
                if any(title in text.lower() for title in ['professor', 'assistant', 'associate', 'lecturer', 'postdoc', 'chair', 'juniorprofessor']):
                    if 5 < len(text) < 200:
                        position = text
                        break

            # Extract email
            email = self.extract_email(soup)

            # Extract research interests
            keywords = ""
            for tag in soup.find_all(['div', 'section', 'p', 'ul']):
                prev_header = tag.find_previous(['h1', 'h2', 'h3', 'h4'])
                if prev_header:
                    header_text = prev_header.get_text().lower()
                    if any(term in header_text for term in ['research', 'interest', 'expertise', 'field', 'forschung', 'schwerpunkt']):
                        text = self.clean_text(tag.get_text())
                        if text and len(text) > 20:
                            keywords = text[:500]
                            break

            if not keywords:
                # Try to find keywords in structured data
                for tag in soup.find_all(['li', 'p']):
                    text = self.clean_text(tag.get_text())
                    if self.is_economics_related(text) and len(text) > 15:
                        keywords = text[:400]
                        break

            return {
                'University': university,
                'Professor Name': name,
                'Position': position or 'Faculty Member',
                'Email': email or 'Not available',
                'Keywords': keywords or 'Economics',
                'Data Link': url
            }

        except Exception as e:
            print(f"    ✗ Error extracting data: {str(e)}")
            return None

    def scrape_hamburg_edle(self):
        """Scrape University of Hamburg EDLE program"""
        url = "https://edle-phd.eu/team_groups/university-of-hamburg/"
        university = "University of Hamburg"

        print(f"\n{'='*75}")
        print(f"SCRAPING: {university} - EDLE Program")
        print(f"{'='*75}\n")

        soup = self.fetch_page(url)
        if not soup:
            return

        # Find all faculty entries
        count = 0
        for item in soup.find_all(['div', 'article', 'li'], class_=re.compile(r'member|person|staff|team', re.I)):
            # Find name
            name = None
            name_tag = item.find(['h2', 'h3', 'h4', 'a'])
            if name_tag:
                name = self.clean_text(name_tag.get_text())

            if not name or len(name) < 3:
                continue

            # Find profile link
            profile_link = None
            link_tag = item.find('a', href=True)
            if link_tag:
                profile_link = urljoin(url, link_tag['href'])

            # Extract info from current page
            position = ""
            email = None
            keywords = ""

            # Look for position
            for tag in item.find_all(['p', 'span', 'div']):
                text = self.clean_text(tag.get_text())
                if any(title in text.lower() for title in ['professor', 'dr.', 'chair']):
                    if len(text) < 150:
                        position = text
                        break

            # Look for email
            email = self.extract_email(item)

            # Look for research interests
            text_content = self.clean_text(item.get_text())
            if len(text_content) > 50:
                keywords = text_content[:400]

            # If we have a profile link, try to get more info
            if profile_link and profile_link not in self.visited_urls:
                profile_data = self.scrape_profile_page(profile_link, name, university)
                if profile_data:
                    self.all_faculty.append(profile_data)
                    count += 1
                    print(f"  ✓ [{count}] {name}")
                    time.sleep(0.3)
                    continue

            # Add with info from listing page
            faculty_info = {
                'University': university,
                'Professor Name': name,
                'Position': position or 'EDLE Faculty',
                'Email': email or 'Not available',
                'Keywords': keywords or 'Economics',
                'Data Link': profile_link or url
            }

            self.all_faculty.append(faculty_info)
            count += 1
            print(f"  ✓ [{count}] {name}")

        print(f"\nTotal from Hamburg: {count}")

    def scrape_cologne_economics(self):
        """Scrape University of Cologne Economics"""
        url = "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs"
        university = "University of Cologne"

        print(f"\n{'='*75}")
        print(f"SCRAPING: {university} - Economics Department")
        print(f"{'='*75}\n")

        soup = self.fetch_page(url)
        if not soup:
            return

        count = 0
        # Find all faculty/staff entries
        for item in soup.find_all(['div', 'article', 'li', 'tr']):
            # Look for names
            name_tag = item.find(['h2', 'h3', 'h4', 'a', 'strong'])
            if not name_tag:
                continue

            name = self.clean_text(name_tag.get_text())

            # Filter out non-names
            if not name or len(name) < 3 or len(name) > 100:
                continue

            # Skip navigation items
            if any(skip in name.lower() for skip in ['contact', 'imprint', 'home', 'search', 'menu']):
                continue

            # Find profile link
            profile_link = None
            link = item.find('a', href=True)
            if link:
                href = link['href']
                profile_link = urljoin(url, href)

            # Extract info
            position = ""
            email = None
            keywords = ""

            # Position
            for tag in item.find_all(['p', 'span', 'div']):
                text = self.clean_text(tag.get_text())
                if any(title in text.lower() for title in ['professor', 'chair', 'dr.', 'juniorprofessor', 'post-doc', 'postdoc']):
                    if 5 < len(text) < 150:
                        position = text
                        break

            # Email
            email = self.extract_email(item)

            # Keywords
            text_content = self.clean_text(item.get_text())
            if len(text_content) > 30:
                keywords = text_content[:400]

            # Try profile page
            if profile_link and profile_link not in self.visited_urls:
                profile_data = self.scrape_profile_page(profile_link, name, university)
                if profile_data:
                    self.all_faculty.append(profile_data)
                    count += 1
                    print(f"  ✓ [{count}] {name}")
                    time.sleep(0.3)
                    continue

            # Add from listing
            faculty_info = {
                'University': university,
                'Professor Name': name,
                'Position': position or 'Economics Faculty',
                'Email': email or 'Not available',
                'Keywords': keywords or 'Economics',
                'Data Link': profile_link or url
            }

            self.all_faculty.append(faculty_info)
            count += 1
            print(f"  ✓ [{count}] {name}")

        print(f"\nTotal from Cologne: {count}")

    def scrape_mannheim_cdse(self):
        """Scrape University of Mannheim CDSE"""
        url = "https://www.uni-mannheim.de/gess/programs/cdse/faculty/faculty-members/"
        university = "University of Mannheim"

        print(f"\n{'='*75}")
        print(f"SCRAPING: {university} - CDSE Program")
        print(f"{'='*75}\n")

        soup = self.fetch_page(url)
        if not soup:
            return

        count = 0
        # Find faculty members
        for item in soup.find_all(['div', 'article', 'li', 'tr']):
            # Find name
            name_tag = item.find(['h2', 'h3', 'h4', 'a', 'strong'])
            if not name_tag:
                continue

            name = self.clean_text(name_tag.get_text())

            if not name or len(name) < 3 or len(name) > 100:
                continue

            # Skip non-names
            if any(skip in name.lower() for skip in ['contact', 'search', 'home', 'faculty members', 'overview']):
                continue

            # Profile link
            profile_link = None
            link = item.find('a', href=True)
            if link:
                profile_link = urljoin(url, link['href'])

            # Extract info
            position = ""
            email = None
            keywords = ""

            for tag in item.find_all(['p', 'span', 'div']):
                text = self.clean_text(tag.get_text())
                if any(title in text.lower() for title in ['professor', 'chair', 'dr.', 'juniorprofessor']):
                    if 5 < len(text) < 150:
                        position = text
                        break

            email = self.extract_email(item)

            text_content = self.clean_text(item.get_text())
            if len(text_content) > 30:
                keywords = text_content[:400]

            # Try profile page
            if profile_link and profile_link not in self.visited_urls:
                profile_data = self.scrape_profile_page(profile_link, name, university)
                if profile_data:
                    self.all_faculty.append(profile_data)
                    count += 1
                    print(f"  ✓ [{count}] {name}")
                    time.sleep(0.3)
                    continue

            # Add from listing
            faculty_info = {
                'University': university,
                'Professor Name': name,
                'Position': position or 'CDSE Faculty',
                'Email': email or 'Not available',
                'Keywords': keywords or 'Economics',
                'Data Link': profile_link or url
            }

            self.all_faculty.append(faculty_info)
            count += 1
            print(f"  ✓ [{count}] {name}")

        print(f"\nTotal from Mannheim: {count}")

    def save_to_excel(self, filename="German_Universities_Economics_Faculty.xlsx"):
        """Save to Excel"""
        if not self.all_faculty:
            print("\n⚠️  No data collected!")
            return

        # Remove duplicates
        seen = set()
        unique_data = []
        for item in self.all_faculty:
            key = (item['University'], item['Professor Name'].lower().strip())
            if key not in seen:
                seen.add(key)
                unique_data.append(item)

        df = pd.DataFrame(unique_data)
        df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]

        # Sort by university
        df = df.sort_values(['University', 'Professor Name'])

        df.to_excel(filename, index=False, engine='openpyxl')

        print(f"\n{'='*75}")
        print(f"✅ SUCCESS! Data saved to: {filename}")
        print(f"{'='*75}")
        print(f"\n📊 Statistics:")
        print(f"  • Total professors: {len(unique_data)}")

        # Breakdown by university
        print(f"\n📋 By University:")
        for uni in df['University'].unique():
            count = len(df[df['University'] == uni])
            print(f"  • {uni}: {count} professors")

        with_email = len([x for x in unique_data if x['Email'] != 'Not available'])
        print(f"\n  • With emails: {with_email} ({with_email/len(unique_data)*100:.1f}%)")

        print(f"\n📄 Sample entries:")
        for i, row in df.head(10).iterrows():
            print(f"\n  {i+1}. {row['Professor Name']} ({row['University']})")
            print(f"     {row['Position']}")
            print(f"     {row['Email']}")

    def run(self):
        """Main execution"""
        print("="*75)
        print("GERMAN UNIVERSITIES ECONOMICS FACULTY SCRAPER")
        print("="*75)
        print("\nUniversities:")
        print("  1. University of Hamburg (EDLE)")
        print("  2. University of Cologne (Economics)")
        print("  3. University of Mannheim (CDSE)")
        print("="*75)

        try:
            self.scrape_hamburg_edle()
            self.scrape_cologne_economics()
            self.scrape_mannheim_cdse()

            self.save_to_excel()

        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()

            if self.all_faculty:
                print("\nSaving partial data...")
                self.save_to_excel("German_Universities_Economics_Faculty_PARTIAL.xlsx")

if __name__ == "__main__":
    scraper = GermanUniversitiesScraper()
    scraper.run()
