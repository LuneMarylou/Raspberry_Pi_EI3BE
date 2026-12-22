"""Enregistre les données du baromètre dans le fichier suivant :
barometre_pression.txt, le programme le créé s'ils n'existe pas.
Modifier le chemin si ces fichiers sont censés être dans un autre dossier que
celui d'exécution du programme."""
import DPS
import seeed_dht
from time import sleep
from fonctions_additionelles import detection_de_fichier

pression = detection_de_fichier('barometre_pression.txt',"Mesures de pression en Pa du baromètre \n")

dps310 = DPS.DPS()

print("En train d'écrire la pression du baromètre, presser Ctrl + C pour quitter")
try:

        while True:

            scaled_p = dps310.calcScaledPressure()
            scaled_t = dps310.calcScaledTemperature()


            p = dps310.calcCompPressure(scaled_p, scaled_t)

            with open(pression, "a") as pr:

                pr.write(f'{p:8.1f}')
                pr.write('\n')


            sleep(1)

except KeyboardInterrupt:

        print("Fin de prise des données.")
