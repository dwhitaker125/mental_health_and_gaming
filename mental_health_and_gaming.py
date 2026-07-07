import pandas as pd

# Read a CSV file into a DataFrame
csv_path = "c:\\Users\\dwhit\\Downloads\\Gamers and Mental Health - Gamers and Mental Health.csv"
df = pd.read_csv(csv_path)

# Show the first few rows
print(df.head())