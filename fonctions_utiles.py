"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Fonctions utilitaires pour la gestion du jeu
"""


"""
Fonction : introduction

Paramètres :
    Aucun

Renvois :
    Aucun
"""
def introduction():
    print("BIENVENUE AU FORT BOYARD !")

    print("[Jeu] > Le joueur doit accomplir des épreuves pour gagner des clés et déverrouiller la salle du trésor.")
    print("[Jeu] > L'objectif est de ramasser trois clés pour accéder à la salle du trésor.")


"""
Fonction : composer_equipe

Paramètres :
    Aucun

Renvois :
    (list[dict[str, str, str, int]]) : Une liste contenant les informations des joueurs, notamment leur nom, profession, rôle (Leader ou Membre) et le nombre de clés gagnées

Description :
    Permet à l'utilisateur de composer une équipe de 1 à 3 joueurs.
    Le rôle de "Leader" est attribué au joueur qui se déclare comme tel ou, par défaut, au premier joueur si aucun leader n'est choisi.
"""
def composer_equipe() -> list[dict[str, str, str, int]]:
    # Demande le nombre de joueurs
    nombre_joueur = int(input("[Joueur] > Combien de joueurs souhaitez-vous avoir ? "))

    while nombre_joueur > 3 or nombre_joueur <= 0:
        print("[Jeu] > Le nombre de joueurs doit être inférieur à 3 et supérieur à 0")
        nombre_joueur = int(input("[Joueur] > Combien de joueurs souhaitez-vous avoir ? "))
    
    equipe = []
    leader = False # Pas encore de leader assigné

    # Boucle pour ajouter chaque joueur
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

    # Attribution du rôle de leader par défaut si aucun n'a été choisi
    if leader == False:
        print("[Jeu] > Aucun leader n'ayant été choisi, le joueur 1 devient donc le leader.")
        equipe[0]["role"] = "Leader"

    return equipe


"""
Fonction : menu_epreuves

Paramètres :
    Aucun

Renvois :
    (int) : L'option choisie par le joueur correspondant à une épreuve

Description :
    Affiche une liste des épreuves disponibles et permet au joueur de choisir une épreuve à réaliser.
"""
def menu_epreuves() -> int:
    epreuves = ["Épreuve de Mathématiques", "Épreuve de Hasard", "Épreuve de Logique", "Enigme du Père Fouras"]
    
    print("[Jeu] > Veuillez choisir une épreuve parmi ceux qui sont proposées (1, 2, 3 ou 4) : ")

    # Affiche les épreuves disponibles
    for i in range(len(epreuves)):
        print("{}. {}".format(i+1, epreuves[i]))

    # Demande le choix de l'épreuve
    choix = int(input("[Joueur] > Votre choix d'épreuve : "))

    # Valide le choix de l'utilisateur
    while choix <= 0 or choix > 4:
        print("[Jeu] > Il faut un nombre entre 1 et 4.")
        choix = int(input("[Joueur] > Votre choix d'épreuve : "))

    return choix


"""
Fonction : choisir_joueur

Paramètres :
    equipe (list[dict[str, str, str, int]]) : La liste des joueurs de l'équipe

Renvois :
    (int) : L'indice du joueur choisi dans la liste

Description :
    Affiche les joueurs de l'équipe et permet à l'utilisateur de sélectionner un joueur pour effectuer une épreuve.
"""
def choisir_joueur(equipe: list[dict[str, str, str, int]]) -> int:
    # Affiche les détails de chaque joueur
    for i in range(len(equipe)):
        joueur = equipe[i]
        print("{}. {}, ({}) - {}".format(i+1, joueur['nom'], joueur['profession'], joueur['role']))

    print("[Gardien] > Quel joueur souhaitez-vous envoyer ?")
    choix = int(input("[Joueur] > Votre choix de joueur : "))

    # Valide le choix de l'utilisateur
    while choix <= 0 or choix > 4:
        print("[Jeu] > Il faut un nombre entre 1 et {}.".format(len(equipe)))
        choix = int(input("[Joueur] > Votre choix de joueur: "))

    return choix


"""
Fonction : enregistrer_historique

Paramètres :
    contenu (list[str]) : le texte qui doit être ajouté au fichier historique

Renvois :
    Aucun

Description :
    Ajoute à la fin du fichier historique.txt les valeurs du paramètre contenu
"""
def enregistrer_historique(contenu: list[str]) -> None:
    # Ajoute la valeur de contenu au fichier historique.txt dans le dossier output
    with open("output/historique.txt", "a") as file:
        file.writelines(contenu)
        file.write("\n")


"""
Fonction : nombre_cle

Paramètres :
    equipe (list[dict[str, str, str, int]]) : La liste des joueurs de l'équipe

Renvois :
    (int) : Le nombre total de clés obtenues par l'équipe

Description :
    Calcule et retourne le nombre total de clés collectées par tous les joueurs de l'équipe.
"""
def nombre_cle(equipe: list[dict[str, str, str, int]]) -> int:
    n_cle = 0

    # Additionne les clés gagnées par chaque joueur
    for joueur in equipe:
        n_cle += joueur["cles_gagnees"]

    return n_cle
