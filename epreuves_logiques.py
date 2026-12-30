"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Gestion des épreuves logiques
"""


from random import randint


"""
[3.3.3] Fonction : détermination du joueur suivant

Paramètres :
    joueur (int) : L'indice du joueur actuel (0 ou 1)

Renvois :
    (int) : L'indice du joueur suivant (0 ou 1)

Description :
    La fonction prend en paramètre l'indice d'un joueur actuel (0 ou 1) et renvoie l'indice du joueur suivant, soit 0 ou 1.
"""
def suiv(joueur: int) -> int:
    # Si joueur = 1, renvoie 0; sinon, renvoie 1
    return (joueur + 1) % 2


"""
[3.3.3] Fonction : génère une grille vide

Paramètres :
    Aucun

Renvois :
    (list[list[str]]) : Une grille 3x3 initialisée avec des espaces vides

Description :
    La fonction génère et retourne une grille vide sous forme de liste 2D de taille 3x3. Chaque case de la grille est initialisée avec un espace vide (" ").
"""
def grille_vide() -> list[list[str]]:
    # Génère une grille de 3 par 3 de caractère " "
    return [[" " for _ in range(3)] for _ in range(3)]


"""
[3.3.3] Fonction : affiche une grille avec un message

Paramètres :
    grille (list[list[str]]) : La grille à afficher
    message (str) : Le message à afficher avant la grille

Renvois :
    Aucun

Description :
    La fonction prend en paramètres une grille (liste 2D) et une chaîne de caractères représentant un message.
"""
def affiche_grille(grille: list[list[str]], message: str) -> None:
    print(message)

    # Parcours la grille ligne par ligne et colonne par colonne et affiche le contenu de chaque case
    print("-------")
    for ligne in grille:
        print("|", end="")
        for case in ligne:
            print(case, end="|")
        print()
    print("-------")


"""
[3.3.3] Fonction : demande une position au joueur

Paramètres :
    Aucun

Renvois :
    (tuple[int, int]) : Les coordonnées de la position choisie par le joueur (ligne, colonne)

Description :
    La fonction demande à l'utilisateur de saisir une position valide sur la grille.
"""
def demande_position() -> (int, int):
    while True:
        position = input("[Joueur] > Entrez la position (ligne,colonne) entre 1 et 3 (ex: 1,2) : ")
        valeurs = [valeur.strip() for valeur in position.split(",")]

        # Saisie sécurisée : deux nombres entre 1 et 3, séparés par une virgule
        if len(valeurs) == 2 and valeurs[0] in ("1", "2", "3") and valeurs[1] in ("1", "2", "3"):
            return (int(valeurs[0])-1, int(valeurs[1])-1) # Pour correspondre avec l'indexation des listes
        print("[Jeu] > Position invalide. Écrivez par exemple 1,2.")


"""
[3.3.3] Fonction : initialise la grille avec des bateaux

Paramètres :
    Aucun

Renvois :
    (list[list[str]]) : Une grille 3x3 avec deux bateaux placés

Description :
    La fonction crée une grille vide pour les bateaux d'un joueur. Elle demande à l'utilisateur de saisir la position des bateaux sous la forme ligne, colonne. Si la position est valide et libre, un bateau est placé à cette case en y mettant la lettre 'B'. L'utilisateur doit placer deux bateaux. La fonction retourne la grille du joueur avec les deux bateaux placés.
"""
def init() -> list[list[str]]:
    grille = grille_vide()

    # Demande à l'utilisateur les coordonnées des bateaux de l'utilisateur
    for bateau in range(2):
        ligne, colonne = demande_position()

        # Saisie sécurisée pour pas superposer 2 bateaux
        while grille[ligne][colonne] != " ":
            print("[Jeu] > La case est déjà occupée par un bateau")
            ligne, colonne = demande_position()
        
        # Place le bateau "B" sur les coordonnées renseignées par l'utilisateur
        grille[ligne][colonne] = "B"

    return grille


"""
[3.3.3] Fonction : gestion d'un tour de jeu

Paramètres :
    joueur (int) : L'indice du joueur actuel (0 pour le joueur humain, 1 pour le maître du jeu)
    grille_tirs_joueur (list[list[str]]) : La grille des tirs du joueur actuel
    grille_adversaire (list[list[str]]) : La grille des bateaux de l'adversaire

Renvois :
    Aucun

Description :
    Cette fonction gère un tour de jeu, où un joueur ou le maître du jeu effectue un tir.
"""
def tour(joueur: int, grille_tirs_joueur: list[list[str]], grille_adversaire: list[list[str]]) -> None:
    """
    Si c'est au tour du joueur (joueur = 0), demande à l'utilisateur où tirer puis place une croix "x" ou un point "." en fonction
    Sinon, le Gardien tire aléatoirement sur la grille, puis place une croix "x" ou un point "." en fonction
    """
    if (joueur == 0):
        ligne, colonne = demande_position()
        print("[Joueur] > Je tire en {},{}".format(ligne+1, colonne+1))
        if grille_adversaire[ligne][colonne] == "B":
            grille_tirs_joueur[ligne][colonne] = "x"
            print("[Gardien] > Tu as coulé mon bateau")
        else:
            grille_tirs_joueur[ligne][colonne] = "."
    else:
        ligne, colonne = randint(0, 2), randint(0, 2)
        print("[Gardien] > Je tire en {},{}.".format(ligne+1, colonne+1))
        if grille_adversaire[ligne][colonne] == "B":
            grille_tirs_joueur[ligne][colonne] = "x"
            print("[Joueur] > Tu as coulé mon bateau.")
        else:
            grille_tirs_joueur[ligne][colonne] = "."


"""
[3.3.3] Fonction : vérifie si le joueur a gagné

Paramètres :
    grille_tirs_joueur (list[list[str]]) : La grille des tirs du joueur

Renvois :
    (bool) : True si tous les bateaux adverses ont été coulés, False sinon

Description :
    La fonction vérifie si tous les bateaux de l'adversaire ont été coulés en comptant le nombre de cases marquées par 'x' sur la grille des tirs.
"""
def gagne(grille_tirs_joueur: list[list[str]]) -> bool:
    compteur = 0

    # Compte le nombre de bateaux touchés représentés par les "x"
    for ligne in grille_tirs_joueur:
        for case in ligne:
            if case == "x":
                compteur += 1
    
    # Si le nombre de bateaux touchés est de 2, renvoie vrai, sinon renvoie faux
    return compteur == 2


"""
[3.3.3] Fonction : gère le déroulement complet du jeu de bataille navale

Paramètres :
    Aucun

Renvois :
    (bool) : True si le joueur humain gagne, False sinon

Description :
    La fonction gère le placement des bateaux, le déroulement des tours de jeu et détermine le gagnant.
"""
def jeu_bataille_navale() -> bool:
    print("[Gardien] > Bienvenue dans l'incroyable jeu de la bataille navale !")
    print("[Jeu] > Vous devez placer 2 bateaux chacun, et éliminer les bateaux adverses afin de gagner.")

    # Initialisation des grilles
    grille_joueur = init()

    affiche_grille(grille_joueur, "[Jeu] > Voici votre grille : ")

    grille_maitre = grille_vide()
    premier_bateau_maitre = (randint(0, 2), randint(0, 2))
    second_bateau_maitre = (randint(0, 2), randint(0, 2))

    # Vérifie que les bateaux ne se chevauchent pas
    while second_bateau_maitre == premier_bateau_maitre:
        second_bateau_maitre = (randint(0, 2), randint(0, 2))

    grille_maitre[premier_bateau_maitre[0]][premier_bateau_maitre[1]] = "B"
    grille_maitre[second_bateau_maitre[0]][second_bateau_maitre[1]] = "B"

    grille_tirs_joueur = grille_vide()
    grille_tirs_maitre = grille_vide()

    joueur_actuel = 0

    # Boucle principale du jeu
    while not gagne(grille_tirs_joueur) and not gagne(grille_tirs_maitre):
        if joueur_actuel == 0:
            tour(joueur_actuel, grille_tirs_joueur, grille_maitre)
        else:
            tour(joueur_actuel, grille_tirs_maitre, grille_joueur)
        joueur_actuel = suiv(joueur_actuel)

    # Vérifie le gagnant
    if gagne(grille_tirs_joueur):
        print("[Gardien] > Bravo, vous avez remporté cette magnifique bataille navale !")
        return True
    else:
        print("[Gardien] > Aïe, vous avez perdu, une prochaine fois peut-être... ?")
        return False
