"""Enregistre les données du thermomètre dans deux fichiers distincts :
thermometre_humidite.txt et thermometre_temperature.txt, le programme les créés s'ils n'existent pas.
Modifier le chemin si ces fichiers sont censés être dans un autre dossier que
celui d'exécution du programme."""

import time
import seeed_dht
from fonctions_additionelles import detection_de_fichier

temperature = detection_de_fichier('thermometre_temperature.txt',"Mesures de température en °C du thermomètre \n")
humidite = detection_de_fichier('thermometre_humidite.txt',"Mesures d'humidité en % du thermomètre \n")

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
