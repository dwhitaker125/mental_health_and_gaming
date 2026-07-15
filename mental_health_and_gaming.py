import sqlite3
import pandas as pd

conn = sqlite3.connect('mental_health_and_gaming.db')

df = pd.read_csv('Gamers and Mental Health - Gamers and Mental Health.csv')


df.to_sql('Gaming', conn, index=False)

conn.close()
print("Clean dataset ready for SQL analysis")