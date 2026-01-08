import pandas as pd

df = pd.read_excel('faculty_data.xlsx')
print(f'Total faculty members: {len(df)}')
print('\nBy University:')
print(df['University'].value_counts())
print(f'\nFaculty with emails: {df[df["Email"] != ""].shape[0]}')
print('\nAll data:')
print(df.to_string())
