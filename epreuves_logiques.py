from random import randint

# [3.3.3] Jeu de bataille navale (Élevée)

# suiv(joueur) : La fonction prend en paramètre l'indice d'un joueur actuel (0 ou 1) et renvoie l'indice du joueur suivant, soit 0 ou 1.
def suiv(joueur: int) -> int:
    return (joueur + 1) % 2

# grille_vide() : La fonction génère et retourne une grille vide sous forme de liste 2D de taille 3x3. Chaque case de la grille est initialisée avec un espace vide (" ").
def grille_vide() -> list[list[str]]:
    return [[" " for _ in range(3)] for _ in range(3)]

# affiche_grille(grille, message) : La fonction prend en paramètres une grille (liste 2D) et une chaîne de caractères représentant un message.
def affiche_grille(grille: list[list[str]], message: str):
    print(message)

    print("-------")
    for ligne in grille:
        print("|", end="")
        for case in ligne:
            print(case, end="|")
        print()
    print("-------")

# demande_position(): La fonction demande à l'utilisateur de saisir une position valide sur la grille.
def demande_position() -> (int, int):
    position_joueur1 = input("Entrez la position (ligne,colonne) entre 1 et 3 (ex: 1,2) :")
    ligne = int(position_joueur1[0])
    colonne = int(position_joueur1[2])
    return (ligne-1, colonne-1) # Pour correspondre avec l'indexation des listes

# init() : La fonction crée une grille vide pour les bateaux d'un joueur. Elle demande à l'utilisateur de saisir la position des bateaux sous la forme ligne, colonne. Si la position est valide et libre, un bateau est placé à cette case en y mettant la lettre 'B'. L'utilisateur doit placer deux bateaux. La fonction retourne la grille du joueur avec les deux bateaux placés.
def init():
    grille = grille_vide()

    for bateau in range(2):
        ligne, colonne = demande_position()

        while grille[ligne][colonne] != " ":
            print("La case est déjà occupée par un bateau")
            ligne, colonne = demande_position()
        
        grille[ligne][colonne] = "B"

    return grille

def tour(joueur: int, grille_tirs_joueur: list[list[str]], grille_adversaire: list[list[str]]):
    if (joueur == 0):
        ligne, colonne = demande_position()
        print("[Joueur] > Je tire en {},{}".format(colonne-1, ligne-1))
        if grille_adversaire[ligne][colonne] == "B":
            grille_tirs_joueur[ligne][colonne] = "x"
            print("[Gardien] > Tu as coulé mon bateau")
        else:
            grille_tirs_joueur[ligne][colonne] = "."
    else:
        ligne, colonne = randint(0, 2), randint(0, 2)
        print("[Gardien] > Je tire en {},{}.".format(colonne+1, ligne+1))
        if grille_adversaire[ligne][colonne] == "B":
            grille_tirs_joueur[ligne][colonne] = "x"
            print("[Joueur] > Tu as coulé mon bateau.")
        else:
            grille_tirs_joueur[ligne][colonne] = "."


# gagne(grille_tirs_joueur) : La fonction prend en paramètre la grille des tirs du joueur.
def gagne(grille_tirs_joueur: list[list[str]]):
    compteur = 0

    for ligne in grille_tirs_joueur:
        for case in ligne:
            if case == "x":
                compteur += 1
    
    return compteur == 2

# jeu_bataille_navale() : Cette fonction gère le déroulement complet du jeu de bataille navale.
def jeu_bataille_navale():
    print("[Gardien] > Bienvenue dans l'incroyable jeu de la bataille navale !")
    print("[Jeu] > Vous devez placer 2 beateaux chacun, et éliminer les bateaux adverses afin de gagner.")

    grille_joueur = init()

    affiche_grille(grille_joueur, "[Jeu] > Voici votre grille : ")

    grille_maitre = grille_vide()
    premier_bateau_maitre = (randint(0, 2), randint(0, 2))
    second_bateau_maitre = (randint(0, 2), randint(0, 2))

    # Vérifie que les bateaux ne sont pas superposés
    while second_bateau_maitre[0] == premier_bateau_maitre[0] or second_bateau_maitre[1] == premier_bateau_maitre[1]:
        second_bateau_maitre = (randint(0, 2), randint(0, 2))

    grille_maitre[premier_bateau_maitre[0]][premier_bateau_maitre[1]] = "B"
    grille_maitre[second_bateau_maitre[0]][second_bateau_maitre[1]] = "B"

    print("grille maitre", grille_maitre)

    grille_tirs_joueur = grille_vide()
    grille_tirs_maitre = grille_vide()

    joueur_actuel = 0

    while not gagne(grille_tirs_joueur) and not gagne(grille_tirs_maitre):
        if joueur_actuel == 0:
            tour(joueur_actuel, grille_tirs_joueur, grille_maitre)
        else:
            tour(joueur_actuel, grille_tirs_maitre, grille_joueur)
        joueur_actuel = suiv(joueur_actuel) 

    if gagne(grille_tirs_joueur):
        print("[Gardien] > Bravo, vous avez remporté cette magnifique bataille navale !")
        return True
    else:
        print("[Gardien] > Aïe, vous avez perdu, une prochaine fois peut-être... ?")
        return False
