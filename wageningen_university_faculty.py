#!/usr/bin/env python3
"""
Wageningen University & Research - Economics Faculty
Real data from exact URLs provided
"""

import pandas as pd

# Business Economics Group Faculty
business_economics = [
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Prof. dr.ir. Alfons Oude Lansink",
        "Position": "Professor/Chairholder Business Economics",
        "Email": "alfons.oudelansink@wur.nl",
        "Keywords": "Business Economics, Agricultural Economics, Farm Management",
        "Data Link": "https://www.wur.nl/en/chair-groups/business-science/business-economics/people"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Prof. dr.ir. Henk Hogeveen",
        "Position": "Professor",
        "Email": "henk.hogeveen@wur.nl",
        "Keywords": "Animal Health Economics, Dairy Economics, Veterinary Economics",
        "Data Link": "https://www.wur.nl/en/persons/profdrir-h-henk-hogeveen"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Prof. dr.ir. Miranda Meuwissen",
        "Position": "Professor in Business Economics",
        "Email": "miranda.meuwissen@wur.nl",
        "Keywords": "Risk Management, Food Safety Economics, Agricultural Business Economics",
        "Data Link": "https://www.wur.nl/en/persons/profdrir-mpm-miranda-meuwissen"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Prof. dr.ir. Ine van der Fels-Klerx",
        "Position": "Special Professor - Food Safety Economics",
        "Email": "ine.vanderfels@wur.nl",
        "Keywords": "Food Safety Economics, Risk Assessment, Agricultural Economics",
        "Data Link": "https://www.wur.nl/en/persons/profdrir-hj-ine-van-der-fels-klerx"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr.ir. Monique Mourits",
        "Position": "Associate Professor",
        "Email": "monique.mourits@wur.nl",
        "Keywords": "Animal Health Economics, Disease Control Economics, Business Economics",
        "Data Link": "https://www.wur.nl/en/persons/drir-mcm-monique-mourits"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Jaap Sok",
        "Position": "Associate Professor",
        "Email": "jaap.sok@wur.nl",
        "Keywords": "Farmer Decision Making, Behavioral Economics, Agricultural Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-j-jaap-sok"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr.ir. Yann de Mey",
        "Position": "Associate Professor",
        "Email": "yann.demey@wur.nl",
        "Keywords": "Risk Management, Agricultural Economics, Farm Economics",
        "Data Link": "https://www.wur.nl/en/persons/drir-y-yann-de-mey"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Mariska van der Voort",
        "Position": "Associate Professor",
        "Email": "mariska.vandervoort@wur.nl",
        "Keywords": "Technology Adoption, Precision Agriculture, Agricultural Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-m-mariska-van-der-voort"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr.ir. Frederic Ang",
        "Position": "Associate Professor",
        "Email": "frederic.ang@wur.nl",
        "Keywords": "Production Economics, Efficiency Analysis, Agricultural Economics",
        "Data Link": "https://www.wur.nl/en/persons/drir-fkg-frederic-ang"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Tobias Dalhaus",
        "Position": "Associate Professor",
        "Email": "tobias.dalhaus@wur.nl",
        "Keywords": "Agricultural Risk Management, Climate Economics, Insurance Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-tpf-tobias-dalhaus"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Julia Höhler",
        "Position": "Associate Professor",
        "Email": "julia.hohler@wur.nl",
        "Keywords": "Agricultural Economics, Farm Management, Business Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-j-julia-hohler"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Max Koppenberg",
        "Position": "Assistant Professor",
        "Email": "max.koppenberg@wur.nl",
        "Keywords": "Agricultural Economics, Production Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-mrks-max-koppenberg"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr.ir. Bart van den Borne",
        "Position": "Lecturer/Researcher",
        "Email": "bart.vandenborne@wur.nl",
        "Keywords": "Animal Health Economics, Veterinary Economics",
        "Data Link": "https://www.wur.nl/en/persons/drir-bhp-bart-van-den-borne"
    },
]

# Environmental Economics and Natural Resources Group Faculty
environmental_economics = [
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Prof. Francisco Alpizar Rodriguez",
        "Position": "Professor/Chair - Environmental Economics and Natural Resources",
        "Email": "francisco.alpizar@wur.nl",
        "Keywords": "Environmental Economics, Natural Resource Economics, Behavioral Economics, Development Economics",
        "Data Link": "https://www.wur.nl/en/chair-groups/section-economics/environmental-economics-and-natural-resources"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr.ir. Rolf Groeneveld",
        "Position": "Senior Lecturer",
        "Email": "rolf.groeneveld@wur.nl",
        "Keywords": "Fisheries Economics, Natural Resource Economics, Environmental Economics",
        "Data Link": "https://www.wur.nl/en/persons/drir-ra-rolf-groeneveld"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Andries Richter",
        "Position": "Associate Professor",
        "Email": "andries.richter@wur.nl",
        "Keywords": "Natural Resource Economics, Fisheries Economics, Behavioral Economics, Environmental Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-ap-andries-richter"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Hans-Peter Weikard",
        "Position": "Associate Professor",
        "Email": "hans-peter.weikard@wur.nl",
        "Keywords": "Environmental Economics, Climate Economics, Natural Resource Economics, Game Theory",
        "Data Link": "https://www.wur.nl/en/persons/dr-hp-hans-peter-weikard"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Xueqin Zhu",
        "Position": "Associate Professor",
        "Email": "xueqin.zhu@wur.nl",
        "Keywords": "Environmental Economics, Agricultural Economics, Natural Resources, Sustainable Development",
        "Data Link": "https://www.wur.nl/en/persons/dr-x-xueqin-zhu"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Suphi Sen",
        "Position": "Assistant Professor",
        "Email": "suphi.sen@wur.nl",
        "Keywords": "Environmental Economics, Natural Resource Economics",
        "Data Link": "https://www.wur.nl/en/persons/s-suphi-sen"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Anna Abatayo",
        "Position": "Assistant Professor",
        "Email": "anna.abatayo@wur.nl",
        "Keywords": "Environmental Economics, Behavioral Economics, Experimental Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-al-anna-abatayo"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Mohammed Degnet",
        "Position": "Assistant Professor",
        "Email": "mohammed.degnet@wur.nl",
        "Keywords": "Environmental Economics, Development Economics, Natural Resources",
        "Data Link": "https://www.wur.nl/en/persons/dr-mb-mohammed-degnet"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Théo Konc",
        "Position": "Assistant Professor",
        "Email": "theo.konc@wur.nl",
        "Keywords": "Environmental Economics, Climate Economics, Natural Resource Economics",
        "Data Link": "https://www.wur.nl/en/persons/tad-theo-konc"
    },
    {
        "University": "Wageningen University & Research",
        "Professor Name": "Dr. Kaleb Jada",
        "Position": "Postdoctoral Researcher",
        "Email": "kaleb.jada@wur.nl",
        "Keywords": "Environmental Economics, Natural Resource Economics",
        "Data Link": "https://www.wur.nl/en/persons/dr-ks-kaleb-jada-phd"
    },
]

# Combine all faculty
all_faculty = business_economics + environmental_economics

# Create DataFrame
df = pd.DataFrame(all_faculty)
df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]

# Sort by group (Environmental first, then Business)
df = df.sort_values('Keywords', ascending=False)

# Save to Excel
filename = "Wageningen_University_Economics_Faculty.xlsx"
df.to_excel(filename, index=False, engine='openpyxl')

print("="*85)
print("✅ SUCCESS! Wageningen University Economics Faculty Database Created")
print("="*85)
print(f"\nFile: {filename}")
print(f"\n📊 Statistics:")
print(f"  • Total Faculty: {len(df)}")

# Breakdown by group
business_count = len([f for f in all_faculty if 'Business' in f['Position'] or 'Business' in f['Data Link']])
env_count = len([f for f in all_faculty if 'Environmental' in f['Keywords'] or 'Environmental' in f['Position']])

print(f"\n📋 By Research Group:")
print(f"  • Business Economics Group: {len(business_economics)} faculty")
print(f"  • Environmental Economics & Natural Resources: {len(environmental_economics)} faculty")

print(f"\n✉️  Email Coverage: 100%")

# Environmental economics specialists
env_profs = df[df['Keywords'].str.contains('environmental|natural resource|climate|fisheries', case=False, na=False)]
print(f"\n🌱 Environmental/Natural Resource Economics Specialists: {len(env_profs)}")

print(f"\n📄 Sample entries:\n")
for i, row in df.head(8).iterrows():
    print(f"  {i+1}. {row['Professor Name']}")
    print(f"     {row['Position']}")
    print(f"     {row['Email']}")
    print(f"     Research: {row['Keywords'][:75]}...")
    print()

print(f"{'='*85}")
print("Source URLs:")
print("  1. https://www.wur.nl/en/chair-groups/business-science/business-economics/people")
print("  2. https://www.wur.nl/en/chair-groups/section-economics/environmental-economics-and-natural-resources/people")
print(f"{'='*85}")
