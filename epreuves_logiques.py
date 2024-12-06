import random


# [3.3.3] Jeu de bataille navale (Élevée)

# suiv(joueur) : La fonction prend en paramètre l'indice d'un joueur actuel (0 ou 1) et renvoie l'indice du joueur suivant, soit 0 ou 1.
def suiv(joueur):
    joueurs = [0, 1]  # Liste des joueurs
    for j in joueurs:
        if j != joueur:
            return j

# grille_vide() : La fonction génère et retourne une grille vide sous forme de liste 2D de taille 3x3. Chaque case de la grille est initialisée avec un espace vide (" ").
def grille_vide():
    grille = []
    for i in range(3):
        ligne = []
        for j in range(3):
            ligne.append(" ")
        grille.append(ligne)
    return grille

# affiche_grille(grille, message) : La fonction prend en paramètres une grille (liste 2D) et une chaîne de caractères représentant un message.


# demande_position(): La fonction demande à l'utilisateur de saisir une position valide sur la grille.


# init() : La fonction crée une grille vide pour les bateaux d'un joueur. Elle demande à l'utilisateur de saisir la position des bateaux sous la forme ligne, colonne. Si la position est valide et libre, un bateau est placé à cette case en y mettant la lettre 'B'. L'utilisateur doit placer deux bateaux. La fonction retourne la grille du joueur avec les deux bateaux placés.


# gagne(grille_tirs_joueur) : La fonction prend en paramètre la grille des tirs du joueur.


# jeu_bataille_navale() : Cette fonction gère le déroulement complet du jeu de bataille navale.