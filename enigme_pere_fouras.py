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

    print("[Père Fouras] > Bienvenue dans ma mythique épreuve ! Voici la question:\n{}".format(enigme["question"]))

    while tentatives > 0:
        reponse_utilisateur = input("[Joueur] > Votre réponse : ")
        reponse_utilisateur = reponse_utilisateur.lower()

        if reponse_utilisateur == enigme["reponse"].lower():
            print("[Père Fouras] > Vous avez trouvé la bonne réponse ! Je vous accorde une seule et unique clé pour cette fois...")
            return True
        
        tentatives -= 1

        if tentatives > 0:
            print("[Père Fouras] > *Alea jecta est* Aïe, aïe, aïe... Votre réponse est fausse ! Attention, il vous reste seulement {} tentative(s).".format(tentatives))
        else:
            print("[Père Fouras] > *Dura lex sed lex* Votre réponse est encore fausse ! Il ne vous reste plus aucune tentative, vous avez donc échoué à mon énigme...")
            print("[Père Fouras] > La solution à mon énigme était : {}".format(enigme["reponse"]))
            return False
