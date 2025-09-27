import sqlite3
database="database.sqlite"
conn=sqlite3.connect(database)
print("database connected successfully")


import pandas as pd
tables= pd.read_sql("""
SELECT * FROM Sqlite_master WHERE type="table";
""",conn)

match = pd.read_sql("""
SELECT * FROM Match WHERE Match_winner IN(7,2);
""", conn)

new_teams = pd.read_sql("""
SELECT * FROM Team WHERE Team_Name LIKE 'D%';
""" , conn)
print(new_teams) 