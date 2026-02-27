import sqlite3
import pandas as pd

conn = sqlite3.connect("basketball.sqlite")
print("Opened database successfully.")

tables_df = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table';", conn)
print("\nTables present in the database:")
print(tables_df)

team_df = pd.read_sql_query("SELECT * FROM Team;", conn)
print("\nTeam table:")
print(team_df.head())

print("\nTeam table columns:")
print(team_df.columns)

query = """
SELECT slugTeam, COUNT(DISTINCT namePlayer) AS total_players
FROM Draft
GROUP BY slugTeam
ORDER BY total_players DESC
LIMIT 10;
"""
top_teams_df = pd.read_sql_query(query, conn)
print("\nTop 10 NBA teams that drafted the most players from university:")
print(top_teams_df)

conn.close()