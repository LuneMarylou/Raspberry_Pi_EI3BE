import sqlite3
con = sqlite3.connect("data.db")
cur = con.cursor()

for row in cur.execute("SELECT temperature, humidite, pression FROM data"):
    print(row)
