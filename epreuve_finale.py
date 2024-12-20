"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Gestion de la salle du trésor
"""


from json import load
from random import choice


"""
[3.5] Fonction : salle de trésor

Paramètres :
    Aucun

Renvois :
    Aucun

Description :
    La fonction gère la phase finale dans la salle du trésor.
    Le joueur reçoit trois indices initiaux et doit deviner le mot-code.
    Le joueur dispose de trois essais. Si une réponse est incorrecte, un nouvel indice est dévoilé.
    Le jeu se termine lorsque le joueur devine le mot-code ou utilise tous ses essais.
"""
def salle_De_Tresor() -> None:
    # Chargement des données d'indices et du mot-code depuis le fichier JSON
    with open("data/indicesSalle.json", encoding="utf-8") as f:
        jeu_tv = load(f)
        # Sélection aléatoire de l'année et de l'émission
        annee = choice(list(jeu_tv["Fort Boyard"].keys()))
        emission = choice(list(jeu_tv["Fort Boyard"][annee].keys()))
        epreuve = jeu_tv["Fort Boyard"][annee][emission]
        indices = epreuve["Indices"]
        mot_code = epreuve["MOT-CODE"]

        # Affichage des trois premiers indices
        print("Les trois premiers indices sont ")
        for i in range(3):
            if i == 2:
                print("et {}.".format(indices[i]))
            else:
                print(indices[i], end=", ")

        # Initialisation des essais et de l'état de la réponse
        essais = 3
        reponse_correcte = False

        # Boucle principale pour demander les réponses au joueur
        while reponse_correcte == False and essais > 0:
            reponse_utilisateur = input("[Joueur] > Votre réponse : ").upper()

            # Vérifie si la réponse est correcte
            if reponse_utilisateur == mot_code:
                reponse_correcte = True
            else:
                # Réduction du nombre d'essais restants
                essais -= 1
                if essais > 0:
                    print("[Gardien] > Ce n'est pas tout à fait juste... Il vous reste seulement", essais, "essai(s).")
                    # Affiche un indice supplémentaire en cas de mauvaise réponse
                    print("[Gardien] > Comme vous êtes faibles d'esprit, voici un autre indice : ", indices[5-essais])
                else:
                    # Message final si le joueur perd tous ses essais
                    print("[Gardien] > C'est la douche froide... Vous avez perdu car vous n'avez plus aucun essai. Le mot était : " + mot_code)

        # Affichage des résultats en fonction de l'issue
        if reponse_correcte:
            print("[Gardien] > Bravo, vous avez réussi les épreuves redoutables du Fort Boyard !")
        else:
            print("[Gardien] > Dommage, vous avez échoué... Peut-être, vous aurez plus de chance la prochaine fois...")
