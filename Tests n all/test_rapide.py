from fonctions_additionelles import detection_de_fichier2
import sqlite3


data = detection_de_fichier2('test.db')
con = sqlite3.connect(data)
cur = con.cursor()

res = cur.execute("SELECT name FROM sqlite_master")
print(res.fetchone()) #renvoit un tuple avec le nom de la table

the_data = [(1,"lol",None)]
cur.executemany("INSERT INTO data VALUES(?, ?, ?)", the_data)
con.commit()

res = cur.execute("SELECT pression FROM data")
print(res.fetchall()) #les scores

con.close()
