#!/usr/bin/env python3
"""
Comprehensive University Faculty Scraper with Research Interests
Extracts: Professor Name, Email, Research, Position, University
"""

import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
import time
from urllib.parse import urljoin, urlparse
import warnings
warnings.filterwarnings('ignore')

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from webdriver_manager.chrome import ChromeDriverManager
    SELENIUM_AVAILABLE = True
except:
    SELENIUM_AVAILABLE = False


class ComprehensiveScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

        if SELENIUM_AVAILABLE:
            print("🤖 Initializing Selenium WebDriver...")
            chrome_options = Options()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--disable-blink-features=AutomationControlled')
            chrome_options.page_load_strategy = 'normal'

            self.driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=chrome_options
            )
            self.driver.set_page_load_timeout(45)
            self.driver.implicitly_wait(10)
        else:
            self.driver = None

    def extract_email(self, soup_or_text):
        """Extract email from soup or text"""
        if isinstance(soup_or_text, str):
            text = soup_or_text
        else:
            mailto = soup_or_text.find('a', href=re.compile(r'mailto:', re.I))
            if mailto:
                email = mailto['href'].replace('mailto:', '').split('?')[0].split(';')[0].strip()
                if '@' in email:
                    return email.lower()
            text = soup_or_text.get_text()

        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b'
        emails = re.findall(pattern, text)
        for email in emails:
            email = email.lower()
            if '@' in email and 'example' not in email and '@media' not in email:
                return email
        return ''

    def extract_research(self, soup):
        """Extract research interests from profile page"""
        research_keywords = [
            'research interest', 'research area', 'research field',
            'expertise', 'specialization', 'focus area',
            'academic interest', 'research topics', 'research theme'
        ]

        # Look for research sections
        for keyword in research_keywords:
            section = soup.find(['h2', 'h3', 'h4', 'strong', 'b', 'dt'],
                              string=re.compile(keyword, re.I))
            if section:
                # Get the next paragraph or list
                next_elem = section.find_next(['p', 'ul', 'div', 'dd'])
                if next_elem:
                    research = next_elem.get_text(strip=True)
                    if len(research) > 20:
                        return research[:500]  # Limit to 500 chars

        # Try to find paragraphs containing research-related text
        all_text = soup.get_text()
        patterns = [
            r'(?:Research interests?|Research areas?)[:\s]+([^.]+(?:\.[^.]+){0,2})',
            r'(?:Expertise|Specialization)[:\s]+([^.]+(?:\.[^.]+){0,2})'
        ]

        for pattern in patterns:
            match = re.search(pattern, all_text, re.I)
            if match:
                return match.group(1).strip()[:500]

        return ''

    def visit_profile(self, url):
        """Visit profile page and extract email and research"""
        try:
            if self.driver:
                self.driver.get(url)
                time.sleep(2)
                soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            else:
                response = requests.get(url, headers=self.headers, timeout=15, verify=False)
                soup = BeautifulSoup(response.text, 'html.parser')

            email = self.extract_email(soup)
            research = self.extract_research(soup)

            return email, research
        except Exception as e:
            print(f"      Error visiting profile: {str(e)[:50]}")
            return '', ''

    # ========== 1. TSINGHUA UNIVERSITY ==========
    def scrape_tsinghua(self):
        print("\n" + "="*70)
        print("🎓 1/12 - TSINGHUA UNIVERSITY")
        print("="*70)

        url = "https://www.sppm.tsinghua.edu.cn/english/Faculty/Full_time_Faculty.htm"
        data = []

        try:
            if self.driver:
                print("📡 Loading page...")
                self.driver.get(url)
                time.sleep(8)

                soup = BeautifulSoup(self.driver.page_source, 'html.parser')

                # Find profile links
                profile_links = soup.find_all('a', href=re.compile(r'\.\./info/\d+/\d+\.htm'))

                if not profile_links:
                    profile_links = soup.find_all('a', href=re.compile(r'info/\d+/\d+\.htm'))

                if not profile_links:
                    all_links = soup.find_all('a', href=True)
                    profile_links = [link for link in all_links
                                   if 'info' in link.get('href', '') and '.htm' in link.get('href', '')]

                print(f"  Found {len(profile_links)} profile links")

                for i, link in enumerate(profile_links[:100], 1):
                    name = link.get_text(strip=True)
                    if not name or len(name) < 2:
                        parent = link.find_parent()
                        if parent:
                            name = parent.get_text(strip=True)[:100]

                    if not name or len(name) < 2:
                        continue

                    prof_url = urljoin(url, link['href'])
                    print(f"  [{i}/{min(len(profile_links), 100)}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Professor',
                        'University': 'Tsinghua University'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

            print(f"\n✅ {len(data)} professors")
        except Exception as e:
            print(f"❌ Error: {e}")

        return data

    # ========== 2. PEKING UNIVERSITY ==========
    def scrape_pku(self):
        print("\n" + "="*70)
        print("🎓 2/12 - PEKING UNIVERSITY")
        print("="*70)

        url = "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
        data = []

        try:
            print("📡 Loading page...")
            response = requests.get(url, headers=self.headers, timeout=45, verify=False)
            soup = BeautifulSoup(response.text, 'html.parser')

            profile_links = soup.find_all('a', href=re.compile(r'/faculty/fulltime/[a-z]/\d+\.htm'))

            if not profile_links:
                profile_links = soup.find_all('a', href=re.compile(r'[a-z]/\d+\.htm'))

            print(f"  Found {len(profile_links)} profile links")

            for i, link in enumerate(profile_links[:100], 1):
                name = link.get_text(strip=True)
                if len(name) < 2:
                    continue

                prof_url = urljoin(url, link['href'])
                print(f"  [{i}] {name[:35]}...", end=' ')

                email, research = self.visit_profile(prof_url)

                data.append({
                    'Professor Name': name,
                    'Email': email,
                    'Research': research,
                    'Position': 'Faculty Member',
                    'University': 'Peking University'
                })

                print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                time.sleep(0.5)

            print(f"\n✅ {len(data)} professors")
        except Exception as e:
            print(f"❌ Error: {e}")

        return data

    # ========== 3. RENMIN UNIVERSITY ==========
    def scrape_renmin(self):
        print("\n" + "="*70)
        print("🎓 3/12 - RENMIN UNIVERSITY")
        print("="*70)

        url = "http://en.spap.ruc.edu.cn/staff/faculty1/index.htm"
        data = []

        try:
            print("📡 Loading page...")
            response = requests.get(url, headers=self.headers, timeout=45, verify=False)
            soup = BeautifulSoup(response.text, 'html.parser')

            all_links = soup.find_all('a', href=True)
            profile_links = []

            for link in all_links:
                href = link['href']
                if any(pattern in href for pattern in ['/faculty/', '/staff/', '/info/', '/teacher/']):
                    if '.htm' in href:
                        profile_links.append(link)

            print(f"  Found {len(profile_links)} profile links")

            for i, link in enumerate(profile_links[:100], 1):
                name = link.get_text(strip=True)
                if len(name) < 2:
                    continue

                prof_url = urljoin(url, link['href'])
                print(f"  [{i}] {name[:35]}...", end=' ')

                email, research = self.visit_profile(prof_url)

                data.append({
                    'Professor Name': name,
                    'Email': email,
                    'Research': research,
                    'Position': 'Faculty Member',
                    'University': 'Renmin University'
                })

                print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                time.sleep(0.5)

            print(f"\n✅ {len(data)} professors")
        except Exception as e:
            print(f"❌ Error: {e}")

        return data

    # ========== 4. ERASMUS UNIVERSITY ROTTERDAM (ERIM) ==========
    def scrape_erasmus(self):
        print("\n" + "="*70)
        print("🎓 4/12 - ERASMUS UNIVERSITY ROTTERDAM (ERIM)")
        print("="*70)

        urls_to_try = [
            "https://www.eur.nl/en/erim/people",
            "https://www.eur.nl/en/erim/faculty",
            "https://www.eur.nl/en/people",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(5)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/people/', '/person/', '/staff/', '/faculty/']):
                        if len(text) > 5 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs:
                                profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:100], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Faculty Member',
                        'University': 'Erasmus University Rotterdam'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 20:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} professors")
        return data

    # ========== 5. NAGOYA UNIVERSITY OF COMMERCE & BUSINESS ==========
    def scrape_nagoya(self):
        print("\n" + "="*70)
        print("🎓 5/12 - NAGOYA UNIVERSITY OF COMMERCE & BUSINESS")
        print("="*70)

        urls_to_try = [
            "https://www.nucba.ac.jp/en/faculty/",
            "https://www.nucba.ac.jp/en/faculty-and-research/",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(8)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/faculty/', '/staff/', '/professor/', '/teacher/']):
                        if len(text) > 3 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs and 'nucba.ac.jp' in full_url:
                                profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:100], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Faculty Member',
                        'University': 'Nagoya University of Commerce & Business'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 10:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} professors")
        return data

    # ========== 6. WAGENINGEN UNIVERSITY ==========
    def scrape_wageningen(self):
        print("\n" + "="*70)
        print("🎓 6/12 - WAGENINGEN UNIVERSITY & RESEARCH")
        print("="*70)

        urls_to_try = [
            "https://www.wur.nl/en/research-results/chair-groups.htm",
            "https://www.wur.nl/en/persons.htm",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(8)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/persons/', '/person/', '/staff/', '/people/']):
                        if len(text) > 5 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs and 'wur.nl' in full_url:
                                profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:100], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Researcher',
                        'University': 'Wageningen University & Research'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 20:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} researchers")
        return data

    # ========== 7. KU LEUVEN ==========
    def scrape_kuleuven(self):
        print("\n" + "="*70)
        print("🎓 7/12 - KU LEUVEN")
        print("="*70)

        urls_to_try = [
            "https://www.kuleuven.be/wieiswie/en/faculty/eb",
            "https://feb.kuleuven.be/eng/research/LIDAM/LIDAM-faculty",
            "https://feb.kuleuven.be/eng/staff",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(8)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/staff/', '/person/', '/people/', 'wieiswie']):
                        if len(text) > 5 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs and 'kuleuven.be' in full_url:
                                profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:100], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Faculty Member',
                        'University': 'KU Leuven'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 20:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} professors")
        return data

    # ========== 8. GHENT UNIVERSITY ==========
    def scrape_ghent(self):
        print("\n" + "="*70)
        print("🎓 8/12 - GHENT UNIVERSITY")
        print("="*70)

        urls_to_try = [
            "https://www.ugent.be/eb/en/research/research-groups",
            "https://www.ugent.be/eb/en",
            "https://telefoonboek.ugent.be/en",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(8)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/people/', '/person/', '/staff/', 'telefoonboek']):
                        if len(text) > 5 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs and 'ugent.be' in full_url:
                                profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:100], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Faculty Member',
                        'University': 'Ghent University'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 20:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} professors")
        return data

    # ========== 9. UCLOUVAIN ==========
    def scrape_uclouvain(self):
        print("\n" + "="*70)
        print("🎓 9/12 - UCLOUVAIN")
        print("="*70)

        urls_to_try = [
            "https://uclouvain.be/en/research-institutes",
            "https://uclouvain.be/en/faculties/lsm",
            "https://uclouvain.be/fr/facultes/lsm/lsm-repertoire.html",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(8)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/repertoire/', '/people/', '/person/', '/staff/']):
                        if len(text) > 5 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs and 'uclouvain.be' in full_url:
                                profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:100], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Faculty Member',
                        'University': 'UCLouvain'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 20:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} professors")
        return data

    # ========== 10. COMENIUS UNIVERSITY BRATISLAVA ==========
    def scrape_bratislava(self):
        print("\n" + "="*70)
        print("🎓 10/12 - COMENIUS UNIVERSITY BRATISLAVA")
        print("="*70)

        urls_to_try = [
            "https://flaw.uniba.sk/en/",
            "https://uniba.sk/en/faculties-and-other-units/faculty-of-law/",
            "https://fmph.uniba.sk/en/",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(8)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/staff/', '/people/', '/faculty/']):
                        if len(text) > 5 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs:
                                profile_links[full_url] = text

                    # Look for academic titles
                    if any(title in text for title in ['Prof', 'Dr.', 'doc.', 'RNDr']):
                        if len(text) > 5 and len(text) < 100 and text not in found_profs:
                            full_url = urljoin(url, href) if not href.startswith('http') else href
                            profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:50], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Faculty Member',
                        'University': 'Comenius University Bratislava'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 10:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} professors")
        return data

    # ========== 11. SLOVAK ACADEMY OF SCIENCES ==========
    def scrape_slovak_academy(self):
        print("\n" + "="*70)
        print("🎓 11/12 - SLOVAK ACADEMY OF SCIENCES")
        print("="*70)

        urls_to_try = [
            "https://www.sav.sk/?lang=en",
            "https://www.ekonom.sav.sk/en/",
        ]

        data = []
        found_profs = set()

        for url in urls_to_try:
            try:
                print(f"📡 Trying {url}...")

                if self.driver:
                    self.driver.get(url)
                    time.sleep(8)
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                else:
                    response = requests.get(url, headers=self.headers, timeout=20)
                    soup = BeautifulSoup(response.text, 'html.parser')

                all_links = soup.find_all('a', href=True)
                profile_links = {}

                for link in all_links:
                    href = link['href']
                    text = link.get_text(strip=True)

                    if any(pattern in href for pattern in ['/people/', '/staff/', '/workers/', '/employee/']):
                        if len(text) > 5 and len(text) < 100:
                            full_url = urljoin(url, href)
                            if text not in found_profs:
                                profile_links[full_url] = text

                    # Look for academic titles
                    if any(title in text for title in ['Prof', 'Dr.', 'RNDr', 'Ing.', 'PhD', 'CSc']):
                        if len(text) > 5 and len(text) < 100 and text not in found_profs:
                            full_url = urljoin(url, href) if not href.startswith('http') else href
                            profile_links[full_url] = text

                print(f"  Found {len(profile_links)} profile links")

                for i, (prof_url, name) in enumerate(list(profile_links.items())[:50], 1):
                    if name in found_profs:
                        continue

                    print(f"  [{i}] {name[:35]}...", end=' ')

                    email, research = self.visit_profile(prof_url)

                    found_profs.add(name)
                    data.append({
                        'Professor Name': name,
                        'Email': email,
                        'Research': research,
                        'Position': 'Researcher',
                        'University': 'Slovak Academy of Sciences'
                    })

                    print(f"{'✓' if email else '⚠️'} {'📚' if research else ''}")
                    time.sleep(0.5)

                if len(data) >= 10:
                    break

            except Exception as e:
                print(f"  ⚠️ Error: {str(e)[:60]}")
                continue

        print(f"\n✅ {len(data)} researchers")
        return data

    # ========== 12. LOAD EXISTING DATA ==========
    def load_existing_data(self):
        """Load data from existing Excel files and add Research field"""
        print("\n" + "="*70)
        print("🎓 12/12 - LOADING EXISTING DATA")
        print("="*70)

        data = []

        # Try to load from existing files
        existing_files = [
            'FINAL_COMPLETE_DATASET.csv',
            'FINAL_COMPLETE_DATASET.xlsx',
            'MASTER_ALL_UNIVERSITIES.xlsx',
            'cologne.xlsx',
            'mannheim.xlsx',
            'hamburg.xlsx',
            'tsinghua.xlsx',
            'pku.xlsx',
            'vienna.xlsx',
            'bratislava.xlsx',
            'slovak_academy.xlsx'
        ]

        for filename in existing_files:
            try:
                if filename.endswith('.csv'):
                    df = pd.read_csv(filename)
                else:
                    df = pd.read_excel(filename)

                print(f"  ✓ Loaded {len(df)} entries from {filename}")

                # Add Research field if not present
                if 'Research' not in df.columns:
                    df['Research'] = ''

                # Ensure all required columns are present
                for col in ['Professor Name', 'Email', 'Research', 'Position', 'University']:
                    if col not in df.columns:
                        if col == 'Email' and 'Phone' in df.columns:
                            continue  # Skip if Phone is there instead
                        df[col] = ''

                # Convert to dict
                for _, row in df.iterrows():
                    data.append({
                        'Professor Name': row.get('Professor Name', ''),
                        'Email': row.get('Email', ''),
                        'Research': row.get('Research', ''),
                        'Position': row.get('Position', ''),
                        'University': row.get('University', '')
                    })

            except Exception as e:
                print(f"  ⚠️  Could not load {filename}: {str(e)[:50]}")
                continue

        print(f"\n✅ Loaded {len(data)} existing entries")
        return data

    def save_excel(self, data, filename):
        """Save to Excel with all fields"""
        if not data:
            print(f"⚠️  No data - skipping")
            return

        df = pd.DataFrame(data, columns=['Professor Name', 'Email', 'Research', 'Position', 'University'])

        filename = f"{filename}.xlsx"
        df.to_excel(filename, index=False, engine='openpyxl')

        emails_count = sum(1 for p in data if p.get('Email'))
        research_count = sum(1 for p in data if p.get('Research'))
        print(f"💾 Saved: {filename} ({len(data)} entries, {emails_count} emails, {research_count} research)")

    def run(self):
        """Scrape all universities and consolidate"""
        print("="*70)
        print("🌐 COMPREHENSIVE UNIVERSITY FACULTY SCRAPER")
        print("="*70)
        print("📧 Extracting: Name, Email, Research, Position, University")
        print("⏱️  This will take 30-45 minutes for complete scraping")
        print("="*70)

        universities = [
            ('tsinghua_new', self.scrape_tsinghua),
            ('pku_new', self.scrape_pku),
            ('renmin_new', self.scrape_renmin),
            ('erasmus', self.scrape_erasmus),
            ('nagoya', self.scrape_nagoya),
            ('wageningen', self.scrape_wageningen),
            ('kuleuven', self.scrape_kuleuven),
            ('ghent', self.scrape_ghent),
            ('uclouvain', self.scrape_uclouvain),
            ('bratislava_new', self.scrape_bratislava),
            ('slovak_academy_new', self.scrape_slovak_academy),
        ]

        all_data = []
        total_emails = 0
        total_research = 0

        # Scrape new universities
        for name, func in universities:
            try:
                data = func()
                if data:
                    self.save_excel(data, name)
                    all_data.extend(data)
                    total_emails += sum(1 for p in data if p.get('Email'))
                    total_research += sum(1 for p in data if p.get('Research'))
                time.sleep(2)
            except Exception as e:
                print(f"❌ Failed {name}: {e}")

        # Load existing data
        try:
            existing_data = self.load_existing_data()
            all_data.extend(existing_data)
        except Exception as e:
            print(f"⚠️  Could not load existing data: {e}")

        # Remove duplicates based on name and university
        seen = set()
        unique_data = []
        for entry in all_data:
            key = (entry.get('Professor Name', ''), entry.get('University', ''))
            if key not in seen and entry.get('Professor Name'):
                seen.add(key)
                unique_data.append(entry)

        # Save consolidated file
        self.save_excel(unique_data, 'COMPREHENSIVE_FINAL_DATASET')

        # Summary
        print("\n" + "="*70)
        print("📊 FINAL SUMMARY")
        print("="*70)
        print(f"Total Professors: {len(unique_data)}")
        print(f"With Emails: {sum(1 for p in unique_data if p.get('Email'))}")
        print(f"With Research Info: {sum(1 for p in unique_data if p.get('Research'))}")
        print(f"Email Coverage: {sum(1 for p in unique_data if p.get('Email'))/len(unique_data)*100 if unique_data else 0:.1f}%")
        print(f"Research Coverage: {sum(1 for p in unique_data if p.get('Research'))/len(unique_data)*100 if unique_data else 0:.1f}%")
        print("="*70)
        print("\n✅ COMPLETE! Check COMPREHENSIVE_FINAL_DATASET.xlsx")
        print("="*70)

        if self.driver:
            self.driver.quit()


def main():
    if not SELENIUM_AVAILABLE:
        print("\n⚠️  Selenium recommended for best results!")
        print("Install: pip install selenium webdriver-manager\n")
        response = input("Continue without Selenium? (y/n): ")
        if response.lower() != 'y':
            return

    scraper = ComprehensiveScraper()
    scraper.run()


if __name__ == "__main__":
    main()
