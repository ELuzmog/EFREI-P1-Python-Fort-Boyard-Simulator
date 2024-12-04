from json import load
from random import choice

def charger_enigmes(fichier: str):
    with open(fichier, encoding="utf-8") as f:
        contenu = load(f)
        contenu = list(contenu)

        return contenu

def enigme_pere_fouras() -> bool:
    enigmes = charger_enigmes("data/enigmesPF.json")
    enigme = choice(enigmes)
    tentatives = 3

    print(enigme["question"])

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
