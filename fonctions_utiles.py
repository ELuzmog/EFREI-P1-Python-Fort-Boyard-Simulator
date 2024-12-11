def introduction():
    print("BIENVENUE AU FORT BOYARD !")

    print("[Jeu] > Le joueur doit accomplir des épreuves pour gagner des clés et déverrouiller la salle du trésor.")
    print("[Jeu] > L'objectif est de ramasser trois clés pour accéder à la salle du trésor.")

def composer_equipe() -> list[dict[str, str, str, int]]:
    nombre_joueur = int(input("[Joueur] > Combien de joueurs souhaitez-vous avoir ? "))

    while nombre_joueur > 3 or nombre_joueur <= 0:
        print("[Jeu] > Le nombre de joueurs doit être inférieur à 3 et supérieur à 0")
        nombre_joueur = int(input("[Joueur] > Combien de joueurs souhaitez-vous avoir ? "))
    
    equipe = []
    leader = False # Pas encore de leader assigné

    for i in range(1, nombre_joueur+1):
        print("JOUEUR", i)
        joueur = {}
        joueur["nom"] = input("[Joueur] > Quel est votre nom ? ")
        joueur["profession"] = input("[Joueur] > Quel est votre profession ? ")
        joueur["role"] = input("[Joueur] > Etes-vous le leader de votre équipe ? (oui/non) ")
        if joueur["role"].lower() == "oui":
            joueur["role"] = "Leader"
            leader = True
        else:
            joueur["role"] = "Membre"
        joueur["cles_gagnees"] = 0

        equipe.append(joueur)

    if leader == False:
        print("[Jeu] > Aucun leader n'ayant été choisi, le joueur 1 devient donc le leader.")
        equipe[0]["role"] = "Leader"

    return equipe
    
def menu_epreuves() -> int:
    epreuves = ["Épreuve de Mathématiques", "Épreuve de Hasard", "Épreuve de Logique", "Enigme du Père Fouras"]
    
    print("[Jeu] > Veuillez choisir une épreuve parmi ceux qui sont proposées (1, 2, 3 ou 4) : ")

    for i in range(len(epreuves)):
        print("{}. {}".format(i+1, epreuves[i]))

    choix = int(input("[Joueur] > Votre choix d'épreuve : "))

    while choix <= 0 or choix > 4:
        print("[Jeu] > Il faut un nombre entre 1 et 4.")
        choix = int(input("[Joueur] > Votre choix d'épreuve : "))

    return choix

def choisir_joueur(equipe: list[dict[str, str, str, int]]) -> int:
    for i in range(len(equipe)):
        joueur = equipe[i]
        print("{}. {}, ({}) - {}".format(i+1, joueur['nom'], joueur['profession'], joueur['role']))

    print("[Gardien] > Quel joueur souhaitez-vous envoyer ?")
    choix = int(input("[Joueur] > Votre choix de joueur : "))

    while choix <= 0 or choix > 4:
        print("[Jeu] > Il faut un nombre entre 1 et {}.".format(len(equipe)))
        choix = int(input("[Joueur] > Votre choix de joueur: "))

    return choix

def enregistrer_historique():
    pass

'''
Fonction ajoutée pour compter le nombre total de clés obtenue
en faisant la somme du nombre de clés obtenue par chacun des joueurs
'''
def nombre_cle(equipe: list[dict[str, str, str, int]]) -> int:
    n_cle = 0
    
    for joueur in equipe:
        n_cle += joueur["cles_gagnees"]

    return n_cle
