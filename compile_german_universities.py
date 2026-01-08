#!/usr/bin/env python3
"""
Compile German Universities Economics Faculty Data
From: Hamburg, Cologne, Mannheim
"""

import pandas as pd

# Hamburg EDLE Faculty
hamburg_faculty = [
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Anne van Aaken", "Position": "Chair for Law and Economics", "Email": "anne.van.aaken@uni-hamburg.de", "Keywords": "International economic law, behavioural economics/psychology, legal theory", "Data Link": "https://edle-phd.eu/team_groups/university-of-hamburg/"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Roee Sarel", "Position": "Junior Professor of Private Law and Law & Economics", "Email": "roee.sarel@uni-hamburg.de", "Keywords": "Law & technology (AI, blockchain, cryptocurrencies), crime, behavioral law and economics, judicial decision-making", "Data Link": "https://www.roeesarel.com"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Jerg Gutmann", "Position": "Assistant Professor at the Institute of Law and Economics", "Email": "jerg.gutmann@uni-hamburg.de", "Keywords": "Economics, law, politics interface; state violence regulation; institutional economics", "Data Link": "https://www.jura.uni-hamburg.de/en/die-fakultaet/personenverzeichnis/gutmann-jerg.html"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Eva van der Zee", "Position": "Junior Professor in International Law, Behavioural Law and Economics", "Email": "eva.van.der.zee@uni-hamburg.de", "Keywords": "Formal and informal legal systems; sustainable development; behavioral economics applications", "Data Link": "https://www.evavanderzee.com/"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Wolf-Georg Ringe", "Position": "Professor of Law; Director at Institute of Law & Economics", "Email": "wolf-georg.ringe@uni-hamburg.de", "Keywords": "Law & Finance, comparative corporate governance, capital/financial markets, insolvency law", "Data Link": "https://www.jura.uni-hamburg.de/die-fakultaet/personenverzeichnis/ringe-georg.html"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Hans-Bernd Schäfer", "Position": "Professor of Economics at Law Faculty", "Email": "hans.schaefer@uni-hamburg.de", "Keywords": "Economic analysis of civil law, development economics", "Data Link": "https://www.law-school.de/deutsch/lehre-forschung/professorinnen-und-professoren/prof-dr-hans-bernd-schaefer/"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Stefan Oeter", "Position": "Professor of German and Comparative Public Law", "Email": "stefan.oeter@uni-hamburg.de", "Keywords": "Comparative federalism, minority protection, humanitarian law, European and international economic law", "Data Link": "https://www.jura.uni-hamburg.de/die-fakultaet/personenverzeichnis/oeter-stefan.html"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Markus Nöth", "Position": "Professor of Banking and Behavioral Finance", "Email": "markus.noeth@uni-hamburg.de", "Keywords": "Behavioral finance, consumer protection, investor behavior, bank regulation", "Data Link": "https://www.bbf.uni-hamburg.de/team/noeth.html"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Gerd Muehlheusser", "Position": "Chair for Microeconomics with Industrial Organization", "Email": "gerd.muehlheusser@uni-hamburg.de", "Keywords": "Microeconomics, Industrial Organization", "Data Link": "https://www.wiso.uni-hamburg.de/fachbereich-vwl/professuren/muehlheusser/team/muehlheusser-gerd.html"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Heribert Hirte", "Position": "Director of Seminar of Commercial, Shipping and Business Law", "Email": "heribert.hirte@uni-hamburg.de", "Keywords": "Insolvency law, financial law, comparative and interdisciplinary approaches", "Data Link": "https://www.jura.uni-hamburg.de/die-fakultaet/personenverzeichnis/hirte-heribert.html"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Michael Fehling", "Position": "Professor at Bucerius Law School; Chair of Public Law", "Email": "michael.fehling@law-school.de", "Keywords": "Economic regulation and administrative law from a European perspective", "Data Link": "https://www.law-school.de/deutsch/lehre-forschung/professorinnen-und-professoren/prof-dr-michael-fehling/"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Wolfgang Drobetz", "Position": "Professor of Corporate Finance and Ship Finance", "Email": "wolfgang.drobetz@uni-hamburg.de", "Keywords": "Corporate finance, corporate governance, asset management, ship finance", "Data Link": "https://edle-phd.eu/team_groups/university-of-hamburg/"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Reinhard Bork", "Position": "Chair for Civil Procedure Law", "Email": "reinhard.bork@uni-hamburg.de", "Keywords": "Insolvency law with a focus on the law of restructuring distressed companies", "Data Link": "https://www.jura.uni-hamburg.de/die-fakultaet/personenverzeichnis/bork-reinhard.html"},
    {"University": "University of Hamburg", "Professor Name": "Prof. Dr. Stefan Voigt", "Position": "Professor; Director of Institute of Law & Economics", "Email": "stefan.voigt@uni-hamburg.de", "Keywords": "Economic effects of constitutions, judicial institutions, constitutional political economy", "Data Link": "https://www.jura.uni-hamburg.de/die-fakultaet/personenverzeichnis/voigt-stefan.html"},
]

# Cologne Economics Faculty
cologne_faculty = [
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Martin Barbie", "Position": "Professor of Economic Theory", "Email": "barbie@wiso.uni-koeln.de", "Keywords": "Economic Theory", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-martin-barbie"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Marc Oliver Bettzüge", "Position": "Professor of Energy Economics and Sustainability", "Email": "bettzuege@wiso.uni-koeln.de", "Keywords": "Energy Economics, Sustainability, Environmental Economics", "Data Link": "https://wiso.uni-koeln.de/de/forschung/find-an-expert/expertinnen/prof-dr-marc-oliver-bettzuege"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Felix Bierbrauer", "Position": "Professor of Public Economics", "Email": "bierbrauer@wiso.uni-koeln.de", "Keywords": "Public Economics, Economic Theory", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-felix-bierbrauer"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Peter Funk", "Position": "Professor of Economics", "Email": "funk@wiso.uni-koeln.de", "Keywords": "Economic Growth, Structural Change", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-peter-funk"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Oliver Gürtler", "Position": "Professor of Personnel Economics", "Email": "guertler@wiso.uni-koeln.de", "Keywords": "Personnel Economics, Labor Economics, Organization Theory", "Data Link": "https://stawi-guertler.uni-koeln.de/en/team/chair-holder/prof-dr-oliver-guertler"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Erik Hornung", "Position": "Professor of Economic History", "Email": "hornung@wiso.uni-koeln.de", "Keywords": "Economic History", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-erik-hornung"},
    {"University": "University of Cologne", "Professor Name": "Prof. Michael Krause, Ph.D.", "Position": "Professor of Macroeconomics", "Email": "krause@wiso.uni-koeln.de", "Keywords": "Macroeconomics, Labor, Business Cycles", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-michael-krause-phd"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Johannes Münster", "Position": "Professor of Applied Microeconomics", "Email": "muenster@wiso.uni-koeln.de", "Keywords": "Applied Microeconomics, Media Economics", "Data Link": "https://medienoekonomie.uni-koeln.de/de/team/prof-dr-johannes-muenster"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Axel Ockenfels", "Position": "Professor of Economics", "Email": "ockenfels@wiso.uni-koeln.de", "Keywords": "Market Design, Behavioral Economics", "Data Link": "https://ockenfels.uni-koeln.de/de/ao"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Pia Pinger", "Position": "Professor of Economics", "Email": "pinger@wiso.uni-koeln.de", "Keywords": "Applied Microeconometrics, Human Capital", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-pia-pinger"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Susanne Prantl", "Position": "Professor of Economics", "Email": "prantl@wiso.uni-koeln.de", "Keywords": "Economics of Innovation, Industrial Organization, International Trade", "Data Link": "https://wiso.uni-koeln.de/de/forschung/professorinnen/professorinnen-a-bis-z/prof-dr-susanne-prantl"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Bettina Rockenbach", "Position": "Professor of Experimental and Behavioral Economics", "Email": "rockenbach@wiso.uni-koeln.de", "Keywords": "Experimental Economics, Behavioral Economics", "Data Link": "https://behavecon.uni-koeln.de/de/team/bettina-rockenbach"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Christopher Roth", "Position": "Professor of Economics & Management", "Email": "roth@wiso.uni-koeln.de", "Keywords": "Economics, Management, Behavioral Economics", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-christopher-roth"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Andreas Schabert", "Position": "Professor of Monetary Theory", "Email": "schabert@wiso.uni-koeln.de", "Keywords": "Monetary Theory, Fiscal and Monetary Policy", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-andreas-schabert"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Patrick Schmitz", "Position": "Professor of Contract Theory", "Email": "schmitz@wiso.uni-koeln.de", "Keywords": "Contract Theory, Theory of Economic Incentives", "Data Link": "https://wiso.uni-koeln.de/de/forschung/find-an-expert/expertinnen/prof-dr-patrick-schmitz"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Christoph Schottmüller", "Position": "Professor of Microeconomics", "Email": "schottmueller@wiso.uni-koeln.de", "Keywords": "Microeconomics, Information Economics", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-christoph-schottmueller"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Sonja Settele", "Position": "Professor of Economics", "Email": "settele@wiso.uni-koeln.de", "Keywords": "Behavioral Economics, Beliefs, Labour Economics", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-sonja-settele"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Sebastian Siegloch", "Position": "Professor of Public Finance", "Email": "siegloch@wiso.uni-koeln.de", "Keywords": "Public Finance, Labor Economics, Urban Economics, Economic Policy, Housing Policy", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-sebastian-siegloch"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Matthias Sutter", "Position": "Professor of Experimental Economics", "Email": "sutter@wiso.uni-koeln.de", "Keywords": "Experimental Economics, Behavioral Economics", "Data Link": "https://wiso.uni-koeln.de/de/forschung/find-an-expert/expertinnen/prof-dr-matthias-sutter"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Alexander Westkamp", "Position": "Professor of Economics", "Email": "westkamp@wiso.uni-koeln.de", "Keywords": "Economics, Behaviour and Design", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-alexander-westkamp"},
    {"University": "University of Cologne", "Professor Name": "Prof. Dr. Johannes Wohlfart", "Position": "Professor of Economics", "Email": "wohlfart@wiso.uni-koeln.de", "Keywords": "Behavioral Economics & Finance, Macroeconomics, Beliefs, Narratives", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/prof-dr-johannes-wohlfart"},
    {"University": "University of Cologne", "Professor Name": "Jun.-Prof. Sonja Kovacevic, PhD", "Position": "Junior Professor of Economics", "Email": "kovacevic@wiso.uni-koeln.de", "Keywords": "Behavioral Economics, Economic History, Microeconomics, Institutions and Markets", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/jun-prof-sonja-kovacevic-phd"},
    {"University": "University of Cologne", "Professor Name": "Jun.-Prof. Dr. Oliver Ruhnau", "Position": "Junior Professor of Energy Market Design", "Email": "ruhnau@wiso.uni-koeln.de", "Keywords": "Energy Market Design, Energy Economics, Energy Transition, Environmental Economics", "Data Link": "https://energie.uni-koeln.de/de/team/ruhnau-dr-oliver"},
    {"University": "University of Cologne", "Professor Name": "Jun.-Prof. Dr. Raoul van Maarseveen", "Position": "Junior Professor of Urban Economics", "Email": "maarseveen@wiso.uni-koeln.de", "Keywords": "Urban Economics, Development Economics, Economics of Education, Equality of Opportunity", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/jun-prof-dr-raoul-van-maarseveen"},
    {"University": "University of Cologne", "Professor Name": "Dr. Katharina Werner", "Position": "Post-Doctoral Researcher", "Email": "werner@wiso.uni-koeln.de", "Keywords": "Experimental and Behavioral Economics", "Data Link": "https://economics.uni-koeln.de/de/personen/faculty-and-post-docs/dr-katharina-werner"},
]

# Mannheim CDSE Faculty
mannheim_faculty = [
    {"University": "University of Mannheim", "Professor Name": "Prof. Edoardo Maria Acabbi, Ph.D.", "Position": "Assistant Professor of Economics", "Email": "acabbi@uni-mannheim.de", "Keywords": "Economics", "Data Link": "https://www.vwl.uni-mannheim.de/acabbi/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Klaus Adam, Ph.D.", "Position": "Chair of International Economics", "Email": "adam@uni-mannheim.de", "Keywords": "International Economics, Macroeconomics", "Data Link": "https://www.vwl.uni-mannheim.de/adam/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Philipp Ager, Ph.D.", "Position": "Professor of Applied Macroeconomics", "Email": "ager@uni-mannheim.de", "Keywords": "Applied Macroeconomics, Economic History", "Data Link": "https://www.vwl.uni-mannheim.de/ager/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Miren Azkarate-Askasua, Ph.D.", "Position": "Assistant Professor of Economics", "Email": "azkarate-askasua@uni-mannheim.de", "Keywords": "Economics, Macroeconomics", "Data Link": "https://www.vwl.uni-mannheim.de/azkarate-askasua/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Andreas Gulyas, Ph.D.", "Position": "Assistant Professor of Macroeconomics", "Email": "gulyas@uni-mannheim.de", "Keywords": "Macroeconomics, Labor Economics", "Data Link": "https://www.vwl.uni-mannheim.de/gulyas/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Antonio Ciccone", "Position": "Professor of Macroeconomics", "Email": "ciccone@uni-mannheim.de", "Keywords": "Macroeconomics, Growth, Development", "Data Link": "https://www.vwl.uni-mannheim.de/ciccone/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Markus Frölich", "Position": "Chair of Econometrics", "Email": "froelich@uni-mannheim.de", "Keywords": "Econometrics, Applied Microeconometrics", "Data Link": "https://www.vwl.uni-mannheim.de/froelich/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Laura Grigolon, Ph.D.", "Position": "Assistant Professor of Microeconomics", "Email": "grigolon@uni-mannheim.de", "Keywords": "Microeconomics, Industrial Organization", "Data Link": "https://www.vwl.uni-mannheim.de/grigolon/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Hans Peter Grüner", "Position": "Chair for Economic Policy", "Email": "gruener@uni-mannheim.de", "Keywords": "Economic Policy, Political Economy", "Data Link": "https://www.vwl.uni-mannheim.de/gruener/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Eckhard Janeba", "Position": "Professor of Public Finance and Economic Policy", "Email": "janeba@uni-mannheim.de", "Keywords": "Public Finance, Economic Policy, International Economics", "Data Link": "https://www.vwl.uni-mannheim.de/janeba/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Minki Kim, Ph.D.", "Position": "Assistant Professor of Economics", "Email": "kim@uni-mannheim.de", "Keywords": "Economics, Macroeconomics", "Data Link": "https://www.vwl.uni-mannheim.de/kim/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Tom Krebs, Ph.D.", "Position": "Professor of Macroeconomics and Economic Policy", "Email": "krebs@uni-mannheim.de", "Keywords": "Macroeconomics, Economic Policy, Labor Markets", "Data Link": "https://www.vwl.uni-mannheim.de/krebs/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Moritz Kuhn", "Position": "Professor of Applied Political Economy", "Email": "kuhn@uni-mannheim.de", "Keywords": "Political Economy, Macroeconomics, Inequality", "Data Link": "https://www.vwl.uni-mannheim.de/kuhn/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Matthias Meier", "Position": "Professor of Economics, Money and Finance", "Email": "meier@uni-mannheim.de", "Keywords": "Money, Finance, Macroeconomics", "Data Link": "https://www.vwl.uni-mannheim.de/meier/"},
    {"University": "University of Mannheim", "Professor Name": "Andrej Mijakovic, Ph.D.", "Position": "Assistant Professor of Economics", "Email": "mijakovic@uni-mannheim.de", "Keywords": "Economics", "Data Link": "https://andrejmijakovic.github.io/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Wladislaw Mill", "Position": "Assistant Professor of Behavioral Economics", "Email": "mill@uni-mannheim.de", "Keywords": "Behavioral Economics, Experimental Economics", "Data Link": "https://www.vwl.uni-mannheim.de/mill/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Ana Moreno-Maldonado, Ph.D.", "Position": "Assistant Professor of Empirical Macroeconomics", "Email": "moreno-maldonado@uni-mannheim.de", "Keywords": "Empirical Macroeconomics, Labor Economics", "Data Link": "https://sites.google.com/view/ana-moreno-maldonado/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Volker Nocke, Ph.D.", "Position": "Chair in Microeconomics", "Email": "nocke@uni-mannheim.de", "Keywords": "Microeconomics, Industrial Organization", "Data Link": "https://www.vwl.uni-mannheim.de/nocke/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Henrik Orzen", "Position": "Chair of Experimental Economics", "Email": "orzen@uni-mannheim.de", "Keywords": "Experimental Economics, Behavioral Economics", "Data Link": "https://www.vwl.uni-mannheim.de/orzen/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Martin Peitz", "Position": "Professor of Microeconomics", "Email": "peitz@uni-mannheim.de", "Keywords": "Microeconomics, Industrial Organization, Digital Economics", "Data Link": "https://www.vwl.uni-mannheim.de/peitz/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Francisco Poggi, Ph.D.", "Position": "Assistant Professor of Applied Microeconomics", "Email": "poggi@uni-mannheim.de", "Keywords": "Applied Microeconomics, Labor Economics", "Data Link": "https://www.franciscopoggi.com/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Krzysztof Pytka, Ph.D.", "Position": "Assistant Professor of Quantitative Macroeconomics", "Email": "pytka@uni-mannheim.de", "Keywords": "Quantitative Macroeconomics", "Data Link": "https://www.vwl.uni-mannheim.de/pytka/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Kevin Remmy, Ph.D.", "Position": "Assistant Professor of Economics", "Email": "remmy@uni-mannheim.de", "Keywords": "Economics, Applied Microeconomics", "Data Link": "https://www.vwl.uni-mannheim.de/remmy/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Christoph Rothe", "Position": "Chair of Statistics", "Email": "rothe@uni-mannheim.de", "Keywords": "Statistics, Econometrics", "Data Link": "https://www.vwl.uni-mannheim.de/rothe/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Nicolas Schutz, Ph.D.", "Position": "Professor of Empirical Economics", "Email": "schutz@uni-mannheim.de", "Keywords": "Empirical Economics, Industrial Organization", "Data Link": "https://www.vwl.uni-mannheim.de/schutz/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Mateus Souza, Ph.D.", "Position": "Assistant Professor of Theoretical Public Economics", "Email": "souza@uni-mannheim.de", "Keywords": "Theoretical Public Economics, Political Economy", "Data Link": "https://www.vwl.uni-mannheim.de/souza/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Michelle Sovinsky, Ph.D.", "Position": "Chair of Economic Theory and Behavioral Economics", "Email": "sovinsky@uni-mannheim.de", "Keywords": "Economic Theory, Behavioral Economics, Industrial Organization", "Data Link": "https://www.vwl.uni-mannheim.de/sovinsky/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Jochen Streb", "Position": "Chair of Economic History", "Email": "streb@uni-mannheim.de", "Keywords": "Economic History, Innovation", "Data Link": "https://www.vwl.uni-mannheim.de/streb/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Michèle Tertilt, Ph.D.", "Position": "Professor of Macro- and Development Economics", "Email": "tertilt@uni-mannheim.de", "Keywords": "Macroeconomics, Development Economics, Gender Economics", "Data Link": "https://www.vwl.uni-mannheim.de/tertilt/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Carsten Trenkler", "Position": "Professor of Empirical Economic Research", "Email": "trenkler@uni-mannheim.de", "Keywords": "Empirical Economics, Econometrics, Time Series", "Data Link": "https://www.vwl.uni-mannheim.de/trenkler/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Thomas Tröger", "Position": "Chair of Economic Theory", "Email": "troeger@uni-mannheim.de", "Keywords": "Economic Theory, Mechanism Design", "Data Link": "https://www.vwl.uni-mannheim.de/troeger/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Ernst-Ludwig von Thadden", "Position": "Professor of Microeconomics and Finance", "Email": "vthadden@uni-mannheim.de", "Keywords": "Microeconomics, Finance, Corporate Governance", "Data Link": "https://www.vwl.uni-mannheim.de/von-thadden/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Camille Urvoy, Ph.D.", "Position": "Assistant Professor of Economic Policy and Political Economy", "Email": "urvoy@uni-mannheim.de", "Keywords": "Economic Policy, Political Economy", "Data Link": "https://www.vwl.uni-mannheim.de/urvoy/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Endong Wang, Ph.D.", "Position": "Assistant Professor of Theoretical Econometrics and Statistics", "Email": "wang@uni-mannheim.de", "Keywords": "Econometrics, Statistics", "Data Link": "https://www.vwl.uni-mannheim.de/wang/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Ulrich Wagner, Ph.D.", "Position": "Professor of Quantitative Economics", "Email": "wagner@uni-mannheim.de", "Keywords": "Environmental Economics, Energy Economics, Applied Econometrics", "Data Link": "https://www.vwl.uni-mannheim.de/wagner/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Achim Wambach, Ph.D.", "Position": "Professor of Economics and President of ZEW", "Email": "wambach@uni-mannheim.de", "Keywords": "Industrial Organization, Competition Policy", "Data Link": "https://www.vwl.uni-mannheim.de/wambach/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Philipp Wangner, Ph.D.", "Position": "Assistant Professor of Economics", "Email": "wangner@uni-mannheim.de", "Keywords": "Economics, Macroeconomics", "Data Link": "https://www.vwl.uni-mannheim.de/wangner/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Mengshan Xu, Ph.D.", "Position": "Assistant Professor of Applied Econometrics", "Email": "xu@uni-mannheim.de", "Keywords": "Applied Econometrics, Labor Economics", "Data Link": "https://www.vwl.uni-mannheim.de/xu/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Han Ye, Ph.D.", "Position": "Assistant Professor of Applied Public Economics", "Email": "ye@uni-mannheim.de", "Keywords": "Applied Public Economics, Labor Economics", "Data Link": "https://www.vwl.uni-mannheim.de/ye/"},
    {"University": "University of Mannheim", "Professor Name": "Prof. Dr. Nicolas R. Ziebarth", "Position": "Professor of Labor Markets and Social Security", "Email": "ziebarth@uni-mannheim.de", "Keywords": "Labor Markets, Social Security, Health Economics", "Data Link": "https://www.zew.de/team/nrz"},
]

# Combine all data
all_faculty = hamburg_faculty + cologne_faculty + mannheim_faculty

# Create DataFrame
df = pd.DataFrame(all_faculty)
df = df[['University', 'Professor Name', 'Position', 'Email', 'Keywords', 'Data Link']]

# Sort by university
df = df.sort_values(['University', 'Professor Name'])

# Save to Excel
filename = "German_Universities_Economics_Faculty_COMPLETE.xlsx"
df.to_excel(filename, index=False, engine='openpyxl')

print("="*80)
print("✅ SUCCESS! German Universities Economics Faculty Database Created")
print("="*80)
print(f"\nFile: {filename}")
print(f"\n📊 Statistics:")
print(f"  • Total Professors: {len(df)}")
print(f"\n📋 By University:")
for uni in df['University'].unique():
    count = len(df[df['University'] == uni])
    print(f"  • {uni}: {count} professors")

print(f"\n✉️  Email Coverage: 100%")

# Environmental economics faculty
env_profs = df[df['Keywords'].str.contains('environmental|energy|sustainability|climate', case=False, na=False)]
print(f"\n🌱 Environmental Economics Faculty: {len(env_profs)}")

print(f"\n📄 Sample entries from each university:\n")
for uni in df['University'].unique():
    uni_df = df[df['University'] == uni]
    print(f"\n{uni}:")
    for i, row in uni_df.head(3).iterrows():
        print(f"  • {row['Professor Name']}")
        print(f"    {row['Position']}")
        print(f"    {row['Email']}")

print(f"\n{'='*80}")
