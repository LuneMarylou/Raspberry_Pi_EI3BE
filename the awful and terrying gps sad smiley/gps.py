"""Enregistre les données du baromètre dans le fichier suivant :
gps_localisation.txt, le programme le créé s'il n'existe pas.
Modifier le chemin si ces fichiers sont censés être dans un autre dossier que
celui d'exécution du programme."""

#from fonctions_additionelles import detection_de_fichier

#localisation = detection_de_fichier('gps_localisation.txt',"Localisation du RaspberryPi en coordonées polaire? \n")

from location_calcs import location_calcs
from grove_gps import GPS

#setAPIkey(None) #mettre une clé API google map si nécessaire

try :
    while True:
        print("test")
        print(getUTCPosition())
        print(getLatitude())
        print(getLongitude())
        print(getNS())
        print(getWE())

except KeyboardInterrupt:
    print("Fin de prise des données.")
