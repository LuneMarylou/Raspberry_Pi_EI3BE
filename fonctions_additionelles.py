import os
from pathlib import Path


def detection_de_fichier(nom_fichier : str, phrase : str) -> str :
    
    """Fonction permettant de détecter si un fichier existe déjà et le créé
    s'il n'existe pas en ajoutant la phrase demandée en première ligne si ce n'est
    pas le cas"""

    dirname = os.path.dirname(__file__)

    chemin_fichier = os.path.join(dirname, 'nom_fichier') #donne le chemin absolu du chemin relatif

    fichier = Path(chemin_fichier)

    #écrit une phrase de description si le fichier n'existe pas encore
    if not temperature.is_file():
        with open(temperature, "a") as t:
            t.write(f"{phrase} \n")

    return fichier #utile pour l'appelle de la fonction write après
