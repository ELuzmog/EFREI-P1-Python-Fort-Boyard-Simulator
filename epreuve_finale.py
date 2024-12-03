from json import load
from random import choice

def salle_De_Tresor():
    with open("C:/Users/Utilisateur/Documents/Efrei/Info/pyfort-pham-mansion-a/data/indicesSalle.json", encoding="utf-8") as f:
        jeu_tv = load(f)
        annee = choice(list(jeu_tv["Fort Boyard"].keys()))
        emission = choice(list(jeu_tv["Fort Boyard"][annee].keys()))
        epreuve = jeu_tv["Fort Boyard"][annee][emission]
        indices = epreuve["Indices"]
        mot_code = epreuve["MOT-CODE"]

        print("Les trois premiers indices sont ")

        for i in range(3):
            if i == 2:
                print(f"et {indices[i]}.")
            else:
                print(indices[i], end=", ")

        essais = 3
        reponse_correcte = False

        while reponse_correcte == False and essais > 0:
            reponse_utilisateur = input("Votre réponse : ")

            if reponse_utilisateur == mot_code:
                reponse_correcte = True
            else:
                essais -= 1
                if essais > 0:
                    print("Ce n'est pas ça... Il vous reste", essais, "essai(s).")
                    print("Voici un autre indice : ", indices[5-essais])
                else:
                    print("Perdu... Vous n'avez plus aucun essai. Le mot était" + mot_code)

        if reponse_correcte:
            print("Bravo, vous avez trouvé le mot-code !")
        else:
            print("Dommage, vous avez échoué.")
