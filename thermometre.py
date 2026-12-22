"""Enregistre les données du thermomètre dans deux fichiers distincts :
humidite.txt et temperature.txt, la fonction les créés s'ils n'existent pas.
Modifier le chemin si ces fichiers sont censés être dans un autre dossier que
celui d'exécution du programme."""

import time
import seeed_dht
import os
from pathlib import Path

dirname = os.path.dirname(__file__)

chemin_temperature  = os.path.join(dirname, 'thermometre_temperature.txt') #donne le chemin absolu du chemin relatif
chemin_humidite = os.path.join(dirname, 'thermometre_humidite.txt')

temperature = Path(chemin_temperature)
humidite = Path(chemin_humidite)

#écrit une phrase de description si le fichier n'existe pas encore
if not temperature.is_file():
    with open(temperature, "a") as t:
        t.write("Mesures de température en °C du thermomètre \n")

if not humidite.is_file():
    with open(humidite, "a") as h:
        h.write("Mesures d'humidité en % du thermomètre \n")


sensor = seeed_dht.DHT("22", 12) #avec le capteur brancher sur le port 22

print("Les données de température et humidité sont en train d'être enrigstrer. Ctrl+C pour quitter.")

try:
    while True:
        humi, temp = sensor.read()
        with open(temperature, "a") as t:
            t.write('{1:.1f}'.format(sensor.dht_type, humi, temp))
            t.write('\n')

        with open(humidite, "a") as h:
            h.write('{2:.1f}'.format(sensor.dht_type, humi, temp))
            h.write('\n')

        time.sleep(1) #à modifier à l'avenir éventuellement

except KeyboardInterrupt:
    print("Fin de prise des données.")
