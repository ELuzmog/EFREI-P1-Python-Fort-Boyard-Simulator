"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Gestion des énigmes du père Fouras
"""


from json import load
from random import choice


"""
[3.4] Charge les éléments présents dans le fichier renseigné et les renvoie.

Paramètres:
    fichiers (str): Chemin relatif du fichier
Renvois:
    contenu (list[dict[str, str, str, str]]): Ensemble des émissions avec les énigmes du père Fouras
"""
def charger_enigmes(fichier: str) -> list[dict[str, str, str, str]]:
    # Charge le fichier et le charge sous format de dictionnaire dans contenu, puis renvoie sous forme de list
    with open(fichier, "r", encoding="utf-8") as f:
        contenu = load(f)
        contenu = list(contenu)

        return contenu


"""
[3.4] Charge les énigmes du père Fouras et fait l'épreuve des énigmes du Père Fouras

Paramètres:
    Aucun : Le fichier génère une énigme du père Fouras
Renvois:
    (bool): Si le joueur a réussi l'épreuve
"""
def enigme_pere_fouras() -> bool:
    # Initialisation des variables locales
    enigmes = charger_enigmes("data/enigmesPF.json")
    enigme = choice(enigmes)
    tentatives = 3

    print("Voici la question:\n{}".format(enigme["question"]))
    
    # L'utilisateur a 3 tentatives pour répondre correctement à l'énigme, la variable tentives décremente à chaque demande
    while tentatives > 0:
        # Demande à l'utilisateur sa réponse à l'énigme
        reponse_utilisateur = input("Votre réponse : ")
        reponse_utilisateur = reponse_utilisateur.lower()

        # Si la réponse de l'utlisateur et la réponse à l'énigme sont égales, renvoie True
        if reponse_utilisateur == enigme["reponse"].lower():
            print("C'est bien ça, bravo ! Voici la clé")
            return True

        # Décrémente le nombre de tentatives restantes
        tentatives -= 1

        # S'il reste des tentatives, recommencer; sinon, renvoie False
        if tentatives > 0:
            print("La réponse est fausse, il vous reste {} tentative(s).".format(tentatives))
        else:
            print("La réponse est fausse, il vous reste aucune tentative, vous avez donc échoué à l'énigme.")
            print("La solution était : {}".format(enigme["reponse"]))
            return False
