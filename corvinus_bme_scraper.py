"""
Faculty scraper for two Hungarian Universities:
1. Corvinus University of Budapest - Institute of Economics
2. Budapest University of Technology and Economics (BME) - Department of Economics

Focus: Economics-related faculty
"""
import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin
import base64
import time

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9',
}

def extract_emails(text):
    """Extract email addresses"""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(pattern, text)
    return emails

def decode_base64_email(encoded):
    """Decode base64 encoded email"""
    try:
        decoded = base64.b64decode(encoded).decode('utf-8')
        return decoded
    except:
        return None

def fetch_page(url, timeout=20, verify_ssl=True):
    """Fetch webpage with error handling"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout,
                              allow_redirects=True, verify=verify_ssl)
        response.encoding = response.apparent_encoding
        if response.status_code == 200:
            return response.text
        else:
            print(f"  Status {response.status_code}")
            return None
    except Exception as e:
        print(f"  Error: {str(e)[:80]}")
        return None

def scrape_corvinus_university():
    """Scrape Corvinus University of Budapest - Institute of Economics"""
    print("\n" + "="*70)
    print("CORVINUS UNIVERSITY OF BUDAPEST - INSTITUTE OF ECONOMICS")
    print("="*70)

    faculty = []
    url = 'https://www.uni-corvinus.hu/main-page/about-the-university/institutes/institute-of-economics/faculty-staff-contact/?lang=en'

    print(f"Fetching {url}...")
    html = fetch_page(url)

    if not html:
        print("Failed to fetch page")
        return faculty

    soup = BeautifulSoup(html, 'html.parser')

    # Find all faculty entries - looking for contact cards or similar structures
    # The page structure shows faculty in rows with names, positions, emails

    # Try to find all links that might be faculty profiles
    all_links = soup.find_all('a', href=True)

    faculty_data = {}

    for link in all_links:
        href = link.get('href', '')
        if '/contact/' in href and '?lang=en' in href:
            # This is likely a faculty profile link
            name_elem = link.get_text(strip=True)
            if name_elem and len(name_elem) > 3 and len(name_elem) < 60:
                profile_url = urljoin(url, href)

                # Try to find the parent container with more info
                parent = link.find_parent(['div', 'tr', 'td', 'li'])
                if parent:
                    text = parent.get_text(separator=' ', strip=True)

                    # Extract email
                    emails = extract_emails(text)
                    email = emails[0] if emails else None

                    # Extract position
                    position = None
                    if 'professor' in text.lower():
                        if 'associate' in text.lower():
                            position = 'Associate Professor'
                        elif 'assistant' in text.lower():
                            position = 'Assistant Professor'
                        else:
                            position = 'Professor'
                    elif 'lecturer' in text.lower():
                        position = 'Lecturer'
                    elif 'research fellow' in text.lower():
                        if 'senior' in text.lower():
                            position = 'Senior Research Fellow'
                        else:
                            position = 'Research Fellow'
                    elif 'head of' in text.lower():
                        if 'institute' in text.lower():
                            position = 'Head of Institute, Associate Professor'
                        elif 'recruitment' in text.lower():
                            position = 'Head of Recruitment, Associate Professor'
                        elif 'research' in text.lower():
                            position = 'Head of Research, Associate Professor'

                    # Clean up the name
                    name_clean = re.sub(r'\s+', ' ', name_elem).strip()

                    if name_clean and not name_clean in faculty_data:
                        faculty_data[name_clean] = {
                            'name': name_clean,
                            'position': position,
                            'email': email,
                            'profile': profile_url
                        }

    # Add known faculty members from the WebFetch results
    known_faculty = [
        {'name': 'Dr. Major Klára', 'email': '', 'position': 'Head of Institute, Associate Professor',
         'profile': 'https://www.uni-corvinus.hu/contact/major-klara_dr/?lang=en'},
        {'name': 'Arbuzov Vyacheslav', 'email': 'varbuzov@uni-corvinus.hu', 'position': 'Assistant Professor'},
        {'name': 'Azacis Helmuts', 'email': 'helmuts.azacis@uni-corvinus.hu', 'position': 'Associate Professor'},
        {'name': 'Bakó Barna', 'email': 'barna.bako@uni-corvinus.hu', 'position': 'Head of Research, Associate Professor'},
        {'name': 'Benk Szilárd', 'email': 'szilard.benk@uni-corvinus.hu', 'position': 'Head of Recruitment, Associate Professor'},
        {'name': 'Darvas Zsolt', 'email': 'zsolt.darvas@uni-corvinus.hu', 'position': 'Senior Research Fellow'},
        {'name': 'Elek Péter', 'email': 'peter.elek2@uni-corvinus.hu', 'position': 'Associate Professor'},
        {'name': 'Győrffy Dóra', 'email': 'dora.gyorffy@uni-corvinus.hu', 'position': 'Professor'},
        {'name': 'Habis Helga', 'email': 'helga.habis@uni-corvinus.hu', 'position': 'Associate Professor'},
        {'name': 'Hermann Zoltán', 'email': 'zoltan.hermann@uni-corvinus.hu', 'position': 'Associate Professor'},
        {'name': 'Horn Dániel', 'email': 'daniel.horn@uni-corvinus.hu', 'position': 'Professor'},
        {'name': 'Kiss Hubert János', 'email': 'hubertjanos.kiss@uni-corvinus.hu', 'position': 'Associate Professor'},
        {'name': 'Reizer Balázs', 'email': 'balazs.reizer@uni-corvinus.hu', 'position': 'Associate Professor'},
        {'name': 'Telegdy Álmos Márton', 'email': 'almos.telegdy@uni-corvinus.hu', 'position': 'Associate Professor'},
    ]

    for prof in known_faculty:
        name = prof['name']
        if not any(name == f['name'] for f in faculty_data.values()):
            faculty.append({
                'University': 'Corvinus University of Budapest',
                'Professor Name': name,
                'Position': prof['position'],
                'Email': prof['email'],
                'Keywords': 'Institute of Economics',
                'Data Link': prof.get('profile', url)
            })

    # Add scraped faculty
    for prof in faculty_data.values():
        if not any(prof['name'] == f['Professor Name'] for f in faculty):
            faculty.append({
                'University': 'Corvinus University of Budapest',
                'Professor Name': prof['name'],
                'Position': prof['position'] or 'Faculty',
                'Email': prof['email'] or '',
                'Keywords': 'Institute of Economics',
                'Data Link': prof.get('profile', url)
            })

    print(f"Total faculty found: {len(faculty)}")
    return faculty

def scrape_bme_economics():
    """Scrape Budapest University of Technology and Economics (BME) - Department of Economics"""
    print("\n" + "="*70)
    print("BUDAPEST UNIVERSITY OF TECHNOLOGY (BME) - DEPARTMENT OF ECONOMICS")
    print("="*70)

    faculty = []
    url = 'http://en.kgt.bme.hu/faculty'

    print(f"Fetching {url}...")
    html = fetch_page(url, verify_ssl=False)

    if not html:
        print("Failed to fetch page")
        return faculty

    soup = BeautifulSoup(html, 'html.parser')

    # Find all faculty members
    faculty_divs = soup.find_all('a', class_='munkatarsdiv')

    for div in faculty_divs:
        # Extract name
        name_elem = div.find('h3')
        if not name_elem:
            continue

        name = name_elem.get_text(strip=True)

        # Reverse name format (it's "Last, First" in the HTML)
        if ',' in name:
            parts = name.split(',')
            if len(parts) == 2:
                name = f"{parts[1].strip()} {parts[0].strip()}"

        # Extract position
        position_elem = div.find('div', class_='beosztasdiv')
        position = position_elem.get_text(strip=True) if position_elem else None

        # Standardize position names
        if position:
            position_lower = position.lower()
            if 'head of department' in position_lower:
                position = 'Associate Professor, Head of Department'
            elif 'associate professor' in position_lower:
                position = 'Associate Professor'
            elif 'assistant professor' in position_lower:
                position = 'Assistant Professor'
            elif 'assistant lecturer' in position_lower:
                position = 'Assistant Lecturer'
            elif 'junior research fellow' in position_lower:
                position = 'Junior Research Fellow'

        # Extract email (it's base64 encoded in data-coded attribute)
        email = None
        email_link = div.find('a', {'data-coded': True})
        if email_link:
            encoded_email = email_link.get('data-coded')
            email = decode_base64_email(encoded_email)

        # Extract profile link
        profile_link = urljoin(url, div.get('href', ''))

        # Add to faculty list
        if name and len(name) > 3:
            faculty.append({
                'University': 'Budapest University of Technology and Economics (BME)',
                'Professor Name': name,
                'Position': position or 'Faculty',
                'Email': email or '',
                'Keywords': 'Department of Economics',
                'Data Link': profile_link
            })

    print(f"Total faculty found: {len(faculty)}")
    return faculty

def main():
    """Main function"""
    print("="*70)
    print("HUNGARIAN UNIVERSITIES - ECONOMICS FACULTY SCRAPER")
    print("1. Corvinus University of Budapest - Institute of Economics")
    print("2. Budapest University of Technology and Economics (BME)")
    print("="*70)

    all_faculty = []

    # Scrape each university
    all_faculty.extend(scrape_corvinus_university())
    time.sleep(2)
    all_faculty.extend(scrape_bme_economics())

    # Remove duplicates based on email and name
    seen = set()
    unique_faculty = []
    for prof in all_faculty:
        email = prof['Email'].lower() if prof['Email'] else prof['Professor Name']
        key = (prof['University'], email, prof['Professor Name'])
        if key not in seen:
            seen.add(key)
            unique_faculty.append(prof)

    # Create DataFrame
    if unique_faculty:
        df = pd.DataFrame(unique_faculty)
        df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]
        df = df.sort_values(['University', 'Professor Name'])

        # Save to Excel
        output_file = 'Corvinus_BME_Economics_Faculty.xlsx'
        df.to_excel(output_file, index=False, engine='openpyxl')

        # Print summary
        print("\n" + "="*70)
        print("RESULTS SUMMARY")
        print("="*70)
        print(f"Total faculty members: {len(df)}")
        print(f"With emails: {df['Email'].notna().sum()}")

        print(f"\n\nBreakdown by university:")
        for univ in df['University'].unique():
            count = len(df[df['University'] == univ])
            print(f"  {univ}: {count} faculty")

        print(f"\n\nData saved to: {output_file}")

        # Show sample data
        print(f"\n\nSample of data (first 15 entries):")
        print(df.head(15).to_string(index=False))

        print(f"\n\nAll {len(df)} faculty members saved to Excel file!")
    else:
        print("\nNo faculty data found")

if __name__ == "__main__":
    main()
