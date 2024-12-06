from json import load
from random import choice

def salle_De_Tresor():
    with open("/data/indicesSalle.json", encoding="utf-8") as f:
        jeu_tv = load(f)
        annee = choice(list(jeu_tv["Fort Boyard"].keys()))
        emission = choice(list(jeu_tv["Fort Boyard"][annee].keys()))
        epreuve = jeu_tv["Fort Boyard"][annee][emission]
        indices = epreuve["Indices"]
        mot_code = epreuve["MOT-CODE"]

        print("Les trois premiers indices sont ")

        for i in range(3):
            if i == 2:
                print("et {}.".format(indices[i]))
            else:
                print(indices[i], end=", ")

        essais = 3
        reponse_correcte = False

        while reponse_correcte == False and essais > 0:
            reponse_utilisateur = input("[Joueur] > Votre réponse : ")

            if reponse_utilisateur == mot_code:
                reponse_correcte = True
            else:
                essais -= 1
                if essais > 0:
                    print("[Gardien] > Ce n'est pas tout à fait juste... Il vous reste seulement", essais, "essai(s).")
                    print("[Gardien] > Comme vous êtes faibles d'esprit, voici un autre indice : ", indices[5-essais])
                else:
                    print("[Gardien] > C'est la douche froide... Vous avez perdu car vous n'avez plus aucun essai. Le mot était : " + mot_code)

        if reponse_correcte:
            print("[Gardien] > Bravo, vous avez réussi les épreuves redoutables du Fort Boyard !")
        else:
            print("[Gardien] > Dommage, vous avez échoué... Peut-être, vous aurez plus de chance la prochaine fois...")
