"""Ecriture directement dans la base de donnée. Pour l'instant la table est
data(temperature, humidite, pression). La locasation et l'heure seront ajoutées
dès que possible."""

from fonctions_additionelles import detection_de_fichier2
import sqlite3
import DPS
import time
import seeed_dht

data = detection_de_fichier2('data.db')
con = sqlite3.connect(data)
cur = con.cursor()

sensor = seeed_dht.DHT("22", 12) #pour le themomètre
dps310 = DPS.DPS() #pour le baromètre

print("En train d'écrire la pression du baromètre, presser Ctrl + C pour quitter")

try:
    while True:


        humi, temp = sensor.read()
        temperature = '{1:.1f}'.format(sensor.dht_type, humi, temp)
        humidite = '{2:.1f}'.format(sensor.dht_type, humi, temp)


        scaled_p = dps310.calcScaledPressure()
        scaled_t = dps310.calcScaledTemperature()
        pression = round(dps310.calcCompPressure(scaled_p, scaled_t),1)


        the_data = [(temperature,humidite,pression)]
        print(the_data)
        cur.executemany("INSERT INTO data VALUES(?, ?, ?)", the_data)
        con.commit()

        time.sleep(1) #à modifier à l'avenir éventuellement

except KeyboardInterrupt:
    print("Fin de prise des données.")
    con.close()
