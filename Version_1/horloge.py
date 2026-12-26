"""Enregistre les données du baromètre dans le fichier suivant :
horloge_temps.txt, le programme le créé s'il n'existe pas.
Modifier le chemin si ces fichiers sont censés être dans un autre dossier que
celui d'exécution du programme."""

from fonctions_additionelles import detection_de_fichier

temps = detection_de_fichier('horloge_temps.txt',"Temps au moment des mesures au format : \n")
