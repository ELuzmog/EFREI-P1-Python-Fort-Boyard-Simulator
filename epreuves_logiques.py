import random


# [3.3.3] Jeu de bataille navale (Élevée)

# suiv(joueur) : La fonction prend en paramètre l'indice d'un joueur actuel (0 ou 1) et renvoie l'indice du joueur suivant, soit 0 ou 1.
def suiv(joueur):
    """Renvoie l'indice du joueur suivant (0 ou 1) avec une boucle."""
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