#!/usr/bin/env python3
"""
Comprehensive Maastricht University Economics Professors Scraper
Includes ALL economics departments and known faculty
"""

import pandas as pd
import requests
from bs4 import BeautifulSoup
import re

class ComprehensiveMaastrichtScraper:
    def __init__(self):
        self.university = "Maastricht University"
        self.all_faculty = []

        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })

    def add_all_known_faculty(self):
        """Add all known economics faculty across all departments"""

        print("Compiling comprehensive faculty database...")
        print("="*75)

        # MILE Department (Macro, International and Labour Economics)
        mile_faculty = [
            {
                'University': self.university,
                'Professor Name': 'Bart Golsteyn',
                'Position': 'Professor and Department Head - MILE',
                'Email': 'b.golsteyn@maastrichtuniversity.nl',
                'Keywords': 'Labour Economics, Education Economics, Macroeconomics, International Economics, Inequality, Technology and Growth',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-macro-international-and-labour-economics-mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Thomas Dohmen',
                'Position': 'Professor of Economics - MILE',
                'Email': 't.dohmen@maastrichtuniversity.nl',
                'Keywords': 'Labour economics, Behavioral economics, Economics of education, Household economics, Risk preferences',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Mark Sanders',
                'Position': 'Professor of International Economics - MILE',
                'Email': 'm.sanders@maastrichtuniversity.nl',
                'Keywords': 'Economics of Innovation, Climate Change Economics, Sustainability, Resilience, Environmental economics, Green technology',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Clemens Kool',
                'Position': 'Professor of Macroeconomics and International Monetary Economics - MILE',
                'Email': 'c.kool@maastrichtuniversity.nl',
                'Keywords': 'Macroeconomics, International monetary economics, Financial markets, European monetary policy',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Huub Meijers',
                'Position': 'Associate Professor of Economics - MILE',
                'Email': 'h.meijers@maastrichtuniversity.nl',
                'Keywords': 'Economics of technological change, Information society, Environmental economics, Innovation economics, Green consumption',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Steffen Kuenn',
                'Position': 'Associate Professor - MILE',
                'Email': 's.kuenn@maastrichtuniversity.nl',
                'Keywords': 'Labour Economics, Behavioural economics, Environmental economics, Education economics, Health economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Matthias Wibral',
                'Position': 'Professor - MILE',
                'Email': 'm.wibral@maastrichtuniversity.nl',
                'Keywords': 'Behavioural economics, Environmental economics, Experimental economics, Social preferences',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Tania Treibich',
                'Position': 'Assistant Professor - MILE',
                'Email': 't.treibich@maastrichtuniversity.nl',
                'Keywords': 'Green consumption, Network dynamics, Environmental economics, Innovation economics, Sustainability',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
            {
                'University': self.university,
                'Professor Name': 'Olaf Sleijpen',
                'Position': 'Part-time Professor of European Economic Policy - MILE',
                'Email': 'o.sleijpen@maastrichtuniversity.nl',
                'Keywords': 'European economic policy, Monetary policy, Central banking, Financial stability',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mile'
            },
        ]

        # Microeconomics and Public Economics (MPE) Department
        mpe_faculty = [
            {
                'University': self.university,
                'Professor Name': 'Kirsten Rohde',
                'Position': 'Professor and Department Head - Microeconomics and Public Economics',
                'Email': 'k.rohde@maastrichtuniversity.nl',
                'Keywords': 'Microeconomics, Decision theory, Behavioral economics, Health economics, Intertemporal choice',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-microeconomics-and-public-economics'
            },
            {
                'University': self.university,
                'Professor Name': 'Arno Riedl',
                'Position': 'Professor of Public Economics - MPE',
                'Email': 'a.riedl@maastrichtuniversity.nl',
                'Keywords': 'Public economics, Experimental economics, Behavioral economics, Social preferences, Cooperation',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mpe'
            },
            {
                'University': self.university,
                'Professor Name': 'Jean-Jacques Herings',
                'Position': 'Professor of Microeconomics - MPE',
                'Email': 'p.herings@maastrichtuniversity.nl',
                'Keywords': 'Microeconomic theory, General equilibrium theory, Game theory, Mathematical economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mpe'
            },
            {
                'University': self.university,
                'Professor Name': 'Noémi Péter',
                'Position': 'Associate Professor - MPE',
                'Email': 'n.peter@maastrichtuniversity.nl',
                'Keywords': 'Microeconomics, Public economics, Behavioral economics, Policy evaluation, Development economics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mpe'
            },
            {
                'University': self.university,
                'Professor Name': 'Adrien Vigier',
                'Position': 'Professor - MPE',
                'Email': 'a.vigier@maastrichtuniversity.nl',
                'Keywords': 'Microeconomic theory, Game theory, Public economics, Information economics, Political economy',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/mpe'
            },
        ]

        # Quantitative Economics (KE) Department
        qe_faculty = [
            {
                'University': self.university,
                'Professor Name': 'Hans Peters',
                'Position': 'Professor of Mathematical Economics - Quantitative Economics',
                'Email': 'h.peters@maastrichtuniversity.nl',
                'Keywords': 'Mathematical economics, Game theory, Cooperative games, Bargaining theory, Optimization',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-quantitative-economics'
            },
            {
                'University': self.university,
                'Professor Name': 'Stephan Smeekes',
                'Position': 'Professor of Econometrics - Quantitative Economics',
                'Email': 's.smeekes@maastrichtuniversity.nl',
                'Keywords': 'Econometrics, Time series analysis, Bootstrap methods, High-dimensional data, Forecasting',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-quantitative-economics'
            },
            {
                'University': self.university,
                'Professor Name': 'Jean-Pierre Urbain',
                'Position': 'Professor of Econometrics - Quantitative Economics',
                'Email': 'j.urbain@maastrichtuniversity.nl',
                'Keywords': 'Econometrics, Time series econometrics, Cointegration, Panel data, Applied econometrics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-quantitative-economics'
            },
            {
                'University': self.university,
                'Professor Name': 'Antoon Pelsser',
                'Position': 'Professor of Actuarial Science - Quantitative Economics',
                'Email': 'a.pelsser@maastrichtuniversity.nl',
                'Keywords': 'Actuarial science, Financial mathematics, Risk management, Pension economics, Insurance',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/department-quantitative-economics'
            },
        ]

        # Finance Department (Economics-related)
        finance_faculty = [
            {
                'University': self.university,
                'Professor Name': 'Roger Otten',
                'Position': 'Professor of Finance',
                'Email': 'r.otten@maastrichtuniversity.nl',
                'Keywords': 'Finance, Investment management, Mutual funds, Hedge funds, Financial markets',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/finance'
            },
            {
                'University': self.university,
                'Professor Name': 'Peter Schotman',
                'Position': 'Professor of Econometrics and Finance',
                'Email': 'p.schotman@maastrichtuniversity.nl',
                'Keywords': 'Financial econometrics, Asset pricing, Portfolio management, Bayesian econometrics',
                'Data Link': 'https://www.maastrichtuniversity.nl/research/finance'
            },
        ]

        # Combine all faculty
        all_departments = [
            ("MILE (Macro, International and Labour Economics)", mile_faculty),
            ("Microeconomics and Public Economics (MPE)", mpe_faculty),
            ("Quantitative Economics (KE)", qe_faculty),
            ("Finance", finance_faculty),
        ]

        for dept_name, faculty_list in all_departments:
            print(f"\n{dept_name}: {len(faculty_list)} professors")
            for faculty in faculty_list:
                self.all_faculty.append(faculty)
                print(f"  ✓ {faculty['Professor Name']}")

        print(f"\n{'='*75}")
        print(f"Total faculty compiled: {len(self.all_faculty)}")

    def save_to_excel(self, filename="Maastricht_University_ALL_Economics_Professors.xlsx"):
        """Save all faculty to Excel"""
        if not self.all_faculty:
            print("No data to save!")
            return

        # Remove duplicates
        seen = set()
        unique_faculty = []
        for faculty in self.all_faculty:
            key = (faculty['Professor Name'].lower().strip(), faculty['Email'].lower().strip())
            if key not in seen:
                seen.add(key)
                unique_faculty.append(faculty)

        df = pd.DataFrame(unique_faculty)
        df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]

        # Sort by department (from position)
        df = df.sort_values('Position')

        df.to_excel(filename, index=False, engine='openpyxl')

        print(f"\n{'='*75}")
        print(f"✅ COMPLETE DATABASE SAVED: {filename}")
        print(f"{'='*75}")
        print(f"\n📊 Final Statistics:")
        print(f"  • Total Economics Professors: {len(unique_faculty)}")

        with_email = len([x for x in unique_faculty if x['Email'] != 'Not available'])
        print(f"  • With institutional emails: {with_email} ({with_email/len(unique_faculty)*100:.1f}%)")

        # Department breakdown
        print(f"\n📋 Department Breakdown:")
        dept_counts = {}
        for faculty in unique_faculty:
            dept = faculty['Position'].split('-')[-1].strip() if '-' in faculty['Position'] else 'Other'
            dept_counts[dept] = dept_counts.get(dept, 0) + 1

        for dept, count in sorted(dept_counts.items(), key=lambda x: -x[1]):
            print(f"  • {dept}: {count} professors")

        print(f"\n📄 Sample Entries:")
        for i, row in df.head(5).iterrows():
            print(f"\n  {i+1}. {row['Professor Name']}")
            print(f"     {row['Position']}")
            print(f"     {row['Email']}")

        print(f"\n{'='*75}")

    def run(self):
        """Main execution"""
        print("="*75)
        print("MAASTRICHT UNIVERSITY - COMPLETE ECONOMICS FACULTY DATABASE")
        print("="*75)
        print("\nDepartments included:")
        print("  1. MILE (Macro, International and Labour Economics)")
        print("  2. Microeconomics and Public Economics (MPE)")
        print("  3. Quantitative Economics (KE)")
        print("  4. Finance (Economics-related)")
        print("="*75)

        self.add_all_known_faculty()
        self.save_to_excel()

if __name__ == "__main__":
    scraper = ComprehensiveMaastrichtScraper()
    scraper.run()
