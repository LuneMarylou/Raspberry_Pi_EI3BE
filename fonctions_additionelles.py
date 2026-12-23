import os
from pathlib import Path
import sqlite3


def detection_de_fichier(nom_fichier : str, phrase : str) -> str :

    """Fonction permettant de détecter si un fichier existe déjà et le créé
    s'il n'existe pas en ajoutant la phrase demandée en première ligne si ce n'est
    pas le cas"""

    dirname = os.path.dirname(__file__)

    chemin_fichier = os.path.join(dirname, nom_fichier) #donne le chemin absolu du chemin relatif

    fichier = Path(chemin_fichier)

    #écrit une phrase de description si le fichier n'existe pas encore
    if not fichier.is_file() and phrase is not None:
        with open(fichier, "a") as t:
            t.write(f"{phrase} \n")

    return fichier #utile pour l'appelle de la fonction write après

def detection_de_fichier2(nom_fichier : str) -> str :

    """Fonction permettant de détecter si un fichier existe déjà et le créé
    s'il n'existe pas en ajoutant la phrase demandée en première ligne si ce n'est
    pas le cas"""

    dirname = os.path.dirname(__file__)

    chemin_fichier = os.path.join(dirname, nom_fichier) #donne le chemin absolu du chemin relatif

    fichier = Path(chemin_fichier)

    #écrit une phrase de description si le fichier n'existe pas encore
    if not fichier.is_file():
        con = sqlite3.connect("tutorial.db")
        cur = con.cursor()
        cur.execute("CREATE TABLE data(temperature, humidite, pression)")

    return fichier #utile pour l'appelle de la fonction write après
