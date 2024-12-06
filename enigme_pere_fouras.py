"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Fonctions pour les énigmes du père Fouras
"""

from json import load
from random import choice

"""
Paramètres:
    fichiers (str): Chemin relatif du fichier
Renvois:
    contenu (list[dict[str, str, str, str]]): Ensemble des émissions avec les énigmes du père Fouras
"""
def charger_enigmes(fichier: str):
    with open(fichier, "r", encoding="utf-8") as f:
        contenu = load(f)
        contenu = list(contenu)

        return contenu

"""
Paramètres:
    Aucun : Le fichier génère une énigme du père Fouras
Renvois:
    (bool): Si le joueur a réussi l'épreuve
"""
def enigme_pere_fouras() -> bool:
    enigmes = charger_enigmes("data/enigmesPF.json")
    enigme = choice(enigmes)
    tentatives = 3

    print("Voici la question:\n{}".format(enigme["question"]))

    while tentatives > 0:
        reponse_utilisateur = input("Votre réponse : ")
        reponse_utilisateur = reponse_utilisateur.lower()

        if reponse_utilisateur == enigme["reponse"].lower():
            print("C'est bien ça, bravo ! Voici la clé")
            return True
        
        tentatives -= 1

        if tentatives > 0:
            print("La réponse est fausse, il vous reste {} tentative(s).".format(tentatives))
        else:
            print("La réponse est fausse, il vous reste aucune tentative, vous avez donc échoué à l'énigme.")
            print("La solution était : {}".format(enigme["reponse"]))
            return False
