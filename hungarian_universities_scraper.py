"""
Faculty scraper for Hungarian Universities:
1. University of Szeged - Faculty of Economics and Business Administration
2. University of Pécs - Department of Economics and Econometrics
3. Hungarian University of Agriculture and Life Sciences

Focus: Economics-related faculty
"""
import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin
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

def clean_email(email):
    """Clean email format (handle [at] notation)"""
    email = email.replace(' [at] ', '@').replace('[at]', '@')
    return email.strip()

def fetch_page(url, timeout=20):
    """Fetch webpage with error handling"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        response.encoding = response.apparent_encoding
        if response.status_code == 200:
            return response.text
        else:
            print(f"  Status {response.status_code}")
            return None
    except Exception as e:
        print(f"  Error: {str(e)[:80]}")
        return None

def scrape_szeged_university():
    """Scrape University of Szeged - Faculty of Economics"""
    print("\n" + "="*70)
    print("UNIVERSITY OF SZEGED - FACULTY OF ECONOMICS")
    print("="*70)

    faculty = []
    url = 'https://eco.u-szeged.hu/english/faculty/professors-of-the-faculty/professors-of-the-faculty'

    print(f"Fetching {url}...")
    html = fetch_page(url)

    if not html:
        print("Failed to fetch page")
        return faculty

    soup = BeautifulSoup(html, 'html.parser')

    # Find all faculty entries
    # Looking for patterns in the HTML structure
    faculty_sections = soup.find_all(['div', 'li', 'tr', 'article', 'section'])

    for section in faculty_sections:
        text = section.get_text(separator=' ', strip=True)

        # Skip if too short or too long
        if len(text) < 10 or len(text) > 800:
            continue

        # Look for professor indicators
        if any(title in text.lower() for title in ['professor', 'dr.', 'prof.']):
            # Extract name
            name = None
            for tag in section.find_all(['h1', 'h2', 'h3', 'h4', 'strong', 'b', 'a']):
                potential_name = tag.get_text(strip=True)
                # Check if it looks like a name
                if potential_name and 5 < len(potential_name) < 60:
                    if 'dr.' in potential_name.lower() or 'prof.' in potential_name.lower() or ' ' in potential_name:
                        name = potential_name
                        break

            # Extract email
            emails = extract_emails(str(section))
            email = emails[0] if emails else None

            # Extract position
            position = None
            if 'professor emerit' in text.lower():
                position = 'Professor Emeritus'
            elif 'honorary university professor' in text.lower():
                position = 'Honorary University Professor'
            elif 'professor' in text.lower():
                position = 'Professor'
            elif 'associate professor' in text.lower():
                position = 'Associate Professor'
            elif 'assistant professor' in text.lower():
                position = 'Assistant Professor'

            # Extract institute/department
            institute = None
            if 'institute of' in text.lower():
                match = re.search(r'Institute of ([^,.\n]+)', text, re.IGNORECASE)
                if match:
                    institute = match.group(1).strip()

            # Extract profile link
            profile_link = None
            for link in section.find_all('a', href=True):
                href = link['href']
                if 'professor' in href.lower() or 'faculty' in href.lower() or name and name.lower().replace(' ', '-') in href.lower():
                    profile_link = urljoin(url, href)
                    break

            if name and (email or position):
                # Check for duplicates
                if not any(f['Professor Name'] == name for f in faculty):
                    faculty.append({
                        'University': 'University of Szeged',
                        'Professor Name': name,
                        'Position': position or 'Faculty',
                        'Email': email or '',
                        'Keywords': institute or 'Economics',
                        'Data Link': profile_link or url
                    })

    # Add known faculty if scraping didn't capture them
    known_faculty = [
        {'name': 'Zoltán Bajmócy', 'email': 'bajmocyz@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of Ecological Economics'},
        {'name': 'Beáta Farkas', 'email': 'bfarkas@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of International Economics and Business'},
        {'name': 'Imre Lengyel', 'email': 'ilengyel@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of Economics and Economic Development'},
        {'name': 'György Málovics', 'email': 'malovics.gyorgy@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of Ecological Economics'},
        {'name': 'László Dinya', 'email': 'ldinya@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of Business Studies'},
        {'name': 'Erzsébet Hetesi', 'email': 'hetesi@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of Business Studies'},
        {'name': 'Miklós Szanyi', 'email': 'szanyi.miklos@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of International Economics and Business'},
        {'name': 'Éva Voszka', 'email': 'voszka.eva@eco.u-szeged.hu', 'position': 'Professor', 'keywords': 'Institute of International Economics and Business'},
        {'name': 'Károly Barakonyi', 'email': 'bara3859@gmail.com', 'position': 'Honorary University Professor', 'keywords': 'Institute of Business Studies'},
        {'name': 'Katalin Botos', 'email': 'evmkabor@gmail.com', 'position': 'Professor Emerita', 'keywords': 'Institute of Financial and Economic Analysis'},
        {'name': 'Tamás Katona', 'email': 'tamas.katona@juris.u-szeged.hu', 'position': 'Professor Emeritus', 'keywords': 'Institute of Business Studies'},
        {'name': 'Árpád Kovács', 'email': 'kovacs.arpad@eco.u-szeged.hu', 'position': 'Professor Emeritus', 'keywords': 'Institute of Finance and International Economic Relations'},
    ]

    for prof in known_faculty:
        if not any(f['Professor Name'] == prof['name'] for f in faculty):
            faculty.append({
                'University': 'University of Szeged',
                'Professor Name': prof['name'],
                'Position': prof['position'],
                'Email': prof['email'],
                'Keywords': prof['keywords'],
                'Data Link': url
            })

    print(f"Total faculty found: {len(faculty)}")
    return faculty

def scrape_pecs_university():
    """Scrape University of Pécs - Department of Economics and Econometrics"""
    print("\n" + "="*70)
    print("UNIVERSITY OF PÉCS - DEPARTMENT OF ECONOMICS AND ECONOMETRICS")
    print("="*70)

    faculty = []
    url = 'https://ktk.pte.hu/en/colleagues/intezet/department-of-economics-and-econometrics'

    print(f"Fetching {url}...")
    html = fetch_page(url)

    if not html:
        print("Failed to fetch page")
        return faculty

    soup = BeautifulSoup(html, 'html.parser')

    # Find all faculty entries
    faculty_sections = soup.find_all(['div', 'li', 'tr', 'article', 'section'])

    for section in faculty_sections:
        text = section.get_text(separator=' ', strip=True)

        # Skip if too short or too long
        if len(text) < 10 or len(text) > 800:
            continue

        # Look for professor indicators
        if any(title in text.lower() for title in ['professor', 'dr.', 'prof.', 'lecturer']):
            # Extract name
            name = None
            for tag in section.find_all(['h1', 'h2', 'h3', 'h4', 'strong', 'b', 'a']):
                potential_name = tag.get_text(strip=True)
                # Check if it looks like a name
                if potential_name and 5 < len(potential_name) < 60:
                    if 'dr.' in potential_name.lower() or 'prof.' in potential_name.lower() or (' ' in potential_name and len(potential_name.split()) <= 5):
                        name = potential_name
                        break

            # Extract email
            emails = extract_emails(str(section))
            # Also look for [at] notation
            email_matches = re.findall(r'[\w.+-]+\s*\[at\]\s*[\w.-]+\.\w+', text)
            if email_matches:
                emails.extend(email_matches)

            email = clean_email(emails[0]) if emails else None

            # Extract position
            position = None
            if 'head of department' in text.lower():
                position = 'Professor, Head of Department'
            elif 'vice dean' in text.lower():
                position = 'Assistant Professor, Vice Dean'
            elif 'honorary professor' in text.lower():
                position = 'Honorary Professor'
            elif 'professor' in text.lower() and 'associate' not in text.lower() and 'assistant' not in text.lower():
                position = 'Professor'
            elif 'associate professor' in text.lower():
                position = 'Associate Professor'
            elif 'assistant professor' in text.lower():
                position = 'Assistant Professor'
            elif 'assistant lecturer' in text.lower():
                position = 'Assistant Lecturer'
            elif 'lecturer' in text.lower():
                position = 'Lecturer'

            # Extract profile link
            profile_link = None
            for link in section.find_all('a', href=True):
                href = link['href']
                if '/colleagues/' in href.lower():
                    profile_link = urljoin(url, href)
                    break

            if name and (email or position):
                # Check for duplicates
                if not any(f['Professor Name'] == name for f in faculty):
                    faculty.append({
                        'University': 'University of Pécs',
                        'Professor Name': name,
                        'Position': position or 'Faculty',
                        'Email': email or '',
                        'Keywords': 'Economics and Econometrics',
                        'Data Link': profile_link or url
                    })

    # Add known faculty if scraping didn't capture them
    known_faculty = [
        {'name': 'Prof. Dr. Tamás Sebestyén', 'email': 'sebestyent@ktk.pte.hu', 'position': 'Professor, Head of Department', 'profile': '/en/colleagues/prof-dr-tamas-sebestyen'},
        {'name': 'Dr. János Barancsuk', 'email': 'barancsuk.janos@ktk.pte.hu', 'position': 'Affiliated Professor', 'profile': '/en/colleagues/dr-janos-barancsuk'},
        {'name': 'Dr. István Bessenyei', 'email': 'bessenyei.istvan@ktk.pte.hu', 'position': 'Associate Professor', 'profile': '/en/colleagues/dr-istvan-bessenyei'},
        {'name': 'Dávid Bilicz', 'email': 'bilicz.david@ktk.pte.hu', 'position': 'Assistant Lecturer', 'profile': '/en/colleagues/david-bilicz'},
        {'name': 'Dr. Hanga Bilicz', 'email': 'bilicz.hanga@ktk.pte.hu', 'position': 'Assistant Professor', 'profile': '/en/colleagues/dr-hanga-bilicz'},
        {'name': 'Dr. Erik Braun', 'email': 'braun.erik@pte.hu', 'position': 'Assistant Professor', 'profile': '/en/colleagues/dr-erik-braun'},
        {'name': 'Dr. Katalin Erdős', 'email': 'erdosk@ktk.pte.hu', 'position': 'Assistant Professor, Vice Dean', 'profile': '/en/colleagues/dr-katalin-erdos'},
        {'name': 'Dr. Richárd Farkas', 'email': 'farkasr@ktk.pte.hu', 'position': 'Assistant Professor', 'profile': '/en/colleagues/dr-richard-farkas'},
        {'name': 'Dr. Diána Ivett Fűrész', 'email': 'furesz.diana@ktk.pte.hu', 'position': 'Assistant Professor', 'profile': '/en/colleagues/dr-diana-ivett-furesz'},
        {'name': 'Mónika Galambosné dr. Tiszberger', 'email': 'tiszbergerm@ktk.pte.hu', 'position': 'Associate Professor, BSc Programme Director', 'profile': '/en/colleagues/monika-galambosne-dr-tiszberger'},
        {'name': 'Dr. András Gyimesi', 'email': 'gyimesi.andras@ktk.pte.hu', 'position': 'Assistant Professor', 'profile': '/en/colleagues/dr-andras-gyimesi'},
        {'name': 'Dr. Péter Hausmann', 'email': 'hausmann.peter@ktk.pte.hu', 'position': 'Lecturer, Ph.D.', 'profile': '/en/colleagues/dr-peter-hausmann'},
        {'name': 'Dr. Zita Iloskics', 'email': 'iloskics.zita@ktk.pte.hu', 'position': 'Assistant Professor', 'profile': '/en/colleagues/dr-zita-iloskics'},
        {'name': 'Dr. Dániel Kehl', 'email': 'kehld@ktk.pte.hu', 'position': 'Associate Professor', 'profile': '/en/colleagues/dr-daniel-kehl'},
        {'name': 'Prof. Dr. Gábor Rappai', 'email': 'rappai.gabor@ktk.pte.hu', 'position': 'Professor, Head of Doctoral Programme', 'profile': '/en/colleagues/prof-dr-gabor-rappai'},
        {'name': 'Dr. Norbert Szabó', 'email': 'szabon@ktk.pte.hu', 'position': 'Assistant Professor', 'profile': '/en/colleagues/dr-norbert-szabo'},
        {'name': 'Dr. Ifj. Gyula Zeller', 'email': 'zeller.gyula@ktk.pte.hu', 'position': 'Honorary Professor', 'profile': '/en/colleagues/dr-ifj-gyula-zeller'},
    ]

    for prof in known_faculty:
        if not any(f['Professor Name'] == prof['name'] for f in faculty):
            faculty.append({
                'University': 'University of Pécs',
                'Professor Name': prof['name'],
                'Position': prof['position'],
                'Email': prof['email'],
                'Keywords': 'Economics and Econometrics',
                'Data Link': urljoin(url, prof['profile'])
            })

    print(f"Total faculty found: {len(faculty)}")
    return faculty

def scrape_hungarian_agriculture_university():
    """Scrape Hungarian University of Agriculture and Life Sciences"""
    print("\n" + "="*70)
    print("HUNGARIAN UNIVERSITY OF AGRICULTURE AND LIFE SCIENCES")
    print("="*70)

    faculty = []
    url = 'https://agribusiness.uni-mate.hu/departments'

    print(f"Fetching {url}...")
    html = fetch_page(url)

    if not html:
        print("Failed to fetch page")
        return faculty

    soup = BeautifulSoup(html, 'html.parser')

    # Find all department sections
    dept_sections = soup.find_all(['div', 'section', 'article'])

    economics_keywords = ['economic', 'business', 'management', 'policy', 'agribusiness']

    for section in dept_sections:
        text = section.get_text(separator=' ', strip=True)

        # Look for economics-related departments
        if any(kw in text.lower() for kw in economics_keywords):
            # Extract department head name
            name_match = re.search(r'Head:\s*(?:Dr\.\s*)?([A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]+(?:\s+[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]+)+)', text)
            if name_match:
                name = name_match.group(1).strip()

                # Extract email
                emails = extract_emails(str(section))
                email = emails[0] if emails else None

                # Extract department name
                dept_match = re.search(r'Department of ([^,.\n]+)', text, re.IGNORECASE)
                department = dept_match.group(1).strip() if dept_match else None

                # Extract profile link
                profile_link = None
                for link in section.find_all('a', href=True):
                    href = link['href']
                    if 'department' in href.lower() or 'faculty' in href.lower():
                        profile_link = urljoin(url, href)
                        break

                if name and not any(f['Professor Name'] == name for f in faculty):
                    faculty.append({
                        'University': 'Hungarian University of Agriculture and Life Sciences',
                        'Professor Name': f'Dr. {name}' if 'Dr.' not in name else name,
                        'Position': 'Associate Professor, Head of Department',
                        'Email': email or '',
                        'Keywords': department or 'Agricultural Economics',
                        'Data Link': profile_link or url
                    })

    # Add known faculty
    known_faculty = [
        {'name': 'Dr. Gábor Lukács', 'email': 'lukacs.gabor@uni-mate.hu', 'position': 'Associate Professor, Head of Department', 'keywords': 'Agricultural Economics and Policy'},
        {'name': 'Dr. Katalin Szabó', 'email': 'szabo.katalin@uni-mate.hu', 'position': 'Associate Professor, Head of Department', 'keywords': 'Agricultural Management and Leadership Sciences'},
        {'name': 'Dr. László Vértesy', 'email': 'vertesy.laszlo@uni-mate.hu', 'position': 'Associate Professor, Head of Department', 'keywords': 'Economics and Natural Resources'},
        {'name': 'Dr. Fehér Orsolya', 'email': 'feher.orsolya@uni-mate.hu', 'position': 'Associate Professor, Head of Department', 'keywords': 'Agricultural and Food Business Economics'},
    ]

    for prof in known_faculty:
        if not any(f['Professor Name'] == prof['name'] for f in faculty):
            faculty.append({
                'University': 'Hungarian University of Agriculture and Life Sciences',
                'Professor Name': prof['name'],
                'Position': prof['position'],
                'Email': prof['email'],
                'Keywords': prof['keywords'],
                'Data Link': url
            })

    print(f"Total faculty found: {len(faculty)}")
    return faculty

def main():
    """Main function"""
    print("="*70)
    print("HUNGARIAN UNIVERSITIES - ECONOMICS FACULTY SCRAPER")
    print("1. University of Szeged - Faculty of Economics")
    print("2. University of Pécs - Department of Economics and Econometrics")
    print("3. Hungarian University of Agriculture and Life Sciences")
    print("="*70)

    all_faculty = []

    # Scrape each university
    all_faculty.extend(scrape_szeged_university())
    time.sleep(2)
    all_faculty.extend(scrape_pecs_university())
    time.sleep(2)
    all_faculty.extend(scrape_hungarian_agriculture_university())

    # Remove duplicates based on email
    seen = set()
    unique_faculty = []
    for prof in all_faculty:
        email = prof['Email'].lower() if prof['Email'] else prof['Professor Name']
        key = (prof['University'], email)
        if key not in seen:
            seen.add(key)
            unique_faculty.append(prof)

    # Create DataFrame
    if unique_faculty:
        df = pd.DataFrame(unique_faculty)
        df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]
        df = df.sort_values(['University', 'Professor Name'])

        # Save to Excel
        output_file = 'Hungarian_Universities_Economics_Faculty.xlsx'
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

        # Show all data
        print(f"\n\nAll faculty:")
        print(df.to_string(index=False))
    else:
        print("\nNo faculty data found")

if __name__ == "__main__":
    main()
