"""
Create separate Excel file for Corvinus University only
"""
import pandas as pd

# Complete Corvinus faculty list
corvinus_faculty = [
    {'name': 'Dr. Major Klára', 'email': '', 'position': 'Head of Institute, Associate Professor'},
    {'name': 'Arbuzov Vyacheslav', 'email': 'varbuzov@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Azacis Helmuts', 'email': 'helmuts.azacis@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Bakó Barna', 'email': 'barna.bako@uni-corvinus.hu', 'position': 'Deputy Head of Institute, Associate Professor / Head of Research, Associate Professor'},
    {'name': 'Benk Szilárd', 'email': 'szilard.benk@uni-corvinus.hu', 'position': 'Deputy Head of Institute, Associate Professor / Head of Recruitment, Associate Professor'},
    {'name': 'Benlialper Ahmet', 'email': 'ahmet.benlialper@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Dr. Zsolt Darvas', 'email': 'zsolt.darvas@uni-corvinus.hu', 'position': 'Senior Research Fellow'},
    {'name': 'Dr. Péter Elek', 'email': 'peter.elek2@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Fujiwara Naoki', 'email': 'naoki.fujiwara@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Gillman Max', 'email': 'max.gillman@uni-corvinus.hu', 'position': 'Research Professor'},
    {'name': 'József Golovics', 'email': 'jozsef.golovics@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Dr. Dóra Győrffy', 'email': 'dora.gyorffy@uni-corvinus.hu', 'position': 'University Professor / Professor'},
    {'name': 'Habis Helga', 'email': 'helga.habis@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Hermann Zoltán', 'email': 'zoltan.hermann@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Horn Dániel', 'email': 'daniel.horn@uni-corvinus.hu', 'position': 'University Teacher / Professor'},
    {'name': 'Dr. Péter Zoltán Isztin', 'email': 'peter.isztin@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Katona Tamás Márton', 'email': 'marton.katona@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Kálecz-Simon András', 'email': 'andras.simon2@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Kerman Toygar Tayyar', 'email': 'toygar.kerman@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Kiss Hubert János', 'email': 'hubertjanos.kiss@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Knapp Bóris', 'email': 'boris.knapp@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Kovács Emese', 'email': 'emese.kovacs@uni-corvinus.hu', 'position': 'Assistant Lecturer'},
    {'name': 'Dr. István Tamás Kónya', 'email': 'istvan.konya@uni-corvinus.hu', 'position': 'Dean of Corvinus Doctoral Schools'},
    {'name': 'Dr. Gergely Kőhegyi', 'email': 'gergely.kohegyi@uni-corvinus.hu', 'position': 'Deputy Head of Institute, Adjunct Professor / Head of Teaching, Assistant Professor'},
    {'name': 'Kuhle Wolfgang', 'email': 'kuhle.wolfgang@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Dr. Izabella Kuncz', 'email': 'izabella.kuncz@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Külpmann Philipp', 'email': 'philipp.kulpmann@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Magó Manuel László', 'email': 'manuel.mago@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Dr. József Miósz', 'email': 'jozsef.misz@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Németh András Olivér', 'email': 'nemeth.andras@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Dr. Németh Petra', 'email': 'petra.nemeth@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Orland Andreas', 'email': 'andreas.orland@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Pálvölgyi Zsigmond', 'email': 'zsigmond.palvolgyi@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Rácz Miklós Olivér', 'email': 'oliver.racz@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Reguly Ágoston', 'email': 'agoston.reguly@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Reizer Balázs', 'email': 'balazs.reizer@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Dr. Miklós Rosta', 'email': 'miklos.rosta@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Dr. Balázs Sárvári', 'email': 'balazs.sarvari@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'von Schweinitz Gregor', 'email': 'gregor.vonschweinitz@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Selei Adrienn', 'email': 'adrienn.selei@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Szabó-Bakos Eszter', 'email': 'eszter.szabo@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Szabó Bence', 'email': 'bence.szabo@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Takács Olga', 'email': 'olga.takacs@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Telegdy Álmos Márton', 'email': 'almos.telegdy@uni-corvinus.hu', 'position': 'Associate Professor'},
    {'name': 'Tenev Anastas', 'email': 'ap.tenev@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Dr. László Tőkés', 'email': 'laszlo.tokes@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Valentinyi Ákos Csaba', 'email': 'akoscsaba.valentinyi@uni-corvinus.hu', 'position': 'Senior Research Fellow'},
    {'name': 'Dr. Miklós Váry', 'email': 'miklos.vary@uni-corvinus.hu', 'position': 'Assistant Professor'},
    {'name': 'Venyige Róbert', 'email': 'robert.venyige@uni-corvinus.hu', 'position': 'Assistant Professor'},
]

print(f"Creating Excel file with {len(corvinus_faculty)} Corvinus faculty members")

# Create Corvinus dataframe
corvinus_data = []
base_url = 'https://www.uni-corvinus.hu/main-page/about-the-university/institutes/institute-of-economics/faculty-staff-contact/?lang=en'

for prof in corvinus_faculty:
    corvinus_data.append({
        'University': 'Corvinus University of Budapest',
        'Professor Name': prof['name'],
        'Position': prof['position'],
        'Email': prof['email'],
        'Keywords': 'Institute of Economics',
        'Data Link': base_url
    })

df = pd.DataFrame(corvinus_data)

# Sort by name
df = df.sort_values('Professor Name')
df = df.reset_index(drop=True)

# Save to Excel
output_file = 'Corvinus_University_Economics_Faculty.xlsx'
df.to_excel(output_file, index=False, engine='openpyxl')

# Print summary
print("\n" + "="*70)
print("CORVINUS UNIVERSITY - INSTITUTE OF ECONOMICS")
print("="*70)
print(f"Total faculty members: {len(df)}")
print(f"With emails: {df['Email'].notna().sum()}")

print(f"\n\nBreakdown by position:")
position_counts = df['Position'].value_counts()
for position, count in position_counts.items():
    print(f"  {position}: {count}")

print(f"\n\nData saved to: {output_file}")

# Show all data
print(f"\n\nAll {len(df)} Corvinus faculty members:")
print(df[['Professor Name', 'Position', 'Email']].to_string(index=False, max_colwidth=55))
