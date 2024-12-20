"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Gestion des épreuves mathématiques
"""


from random import randint, choice


"""
[3.1.1] Fonction : calcule la factorielle de n

Paramètres :
    n (int) : Le nombre dont on souhaite calculer la factorielle

Renvois :
    resultat (int) : La valeur de la factorielle de n
"""
def factorielle(n) -> bool:
    # Initialisation du résultat à 1
    resultat = 1
    # Boucle pour multiplier chaque entier de 1 à n
    for i in range(1, n + 1):
        resultat *= i
    return resultat


"""
[3.1.1] Fonction : épreuve mathématique de la factorielle

Paramètres :
    Aucun

Renvois :
    (bool) : True si le joueur a répondu correctement, False sinon
"""
def epreuve_math_factorielle() -> bool:
    # Génère un nombre aléatoire entre 1 et 10
    n = randint(1, 10)
    print("[Gardien] > Êtes-vous prêt ? C'est l'heure de l'épreuve de Mathématiques ! Calculer la factorielle de {}.".format(n))

    # Saisie sécurisée de l'utilisateur
    reponse_valide = False
    while not reponse_valide:
        reponse = input("[Joueur] > Votre réponse est : ")
        # Vérifie si la saisie est un entier positif
        if reponse.isdigit():
            reponse_valide = True
            reponse = int(reponse)
        else:
            print("[Jeu] > Veuillez entrer un nombre entier positif.")

    # Vérifie si la réponse est correcte
    if reponse == factorielle(n):
        print("[Gardien] > Bonne réponse ! Vous remportez une clé.")
        return True
    else:
        print("[Gardien] > Aïe, mauvaise réponse ! La réponse correcte était {}.".format(factorielle(n)))
        return False


"""
[3.1.3] Fonction : vérifier si un nombre est premier

Paramètres :
    n (int) : Le nombre à vérifier

Renvois :
    (bool) : True si n est premier, False sinon.
"""
def est_premier(n) -> bool:
    # Un nombre inférieur ou égal à 1 n'est pas premier
    if n <= 1:
        return False
    # Vérifie si n est divisible par un entier de 2 à racine carrée de n
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


"""
[3.1.3] Fonction : trouver le premier nombre premier supérieur ou égal à n

Paramètres :
    n (int) : Le nombre de départ

Renvois :
    (int) : Le premier nombre premier supérieur ou égal à n
"""
def premier_plus_proche(n) -> int:
    # Incrémente n jusqu'à ce qu'un nombre premier soit trouvé
    while not est_premier(n):
        n += 1
    return n


"""
[3.1.3] Fonction : épreuve mathématique des nombres premiers

Paramètres :
    Aucun

Renvois :
    (bool) : True si le joueur a répondu correctement, False sinon
"""
def epreuve_math_premier() -> int:
    # Génère un nombre aléatoire entre 10 et 20
    n = randint(10, 20)
    print("[Gardien] > Êtes-vous prêt ? C'est l'heure de l'épreuve de Mathématiques ! Trouver le nombre premier supérieur ou égal à {}.".format(n))

    # Saisie sécurisée de l'utilisateur
    reponse_valide = False
    while not reponse_valide:
        reponse = input("[Joueur] > Votre réponse est : ")
        # Vérifie si la saisie est un entier positif
        if reponse.isdigit():
            reponse_valide = True
            reponse = int(reponse)
        else:
            print("[Jeu] > Veuillez entrer un nombre entier positif.")

    # Calcule la solution correcte
    solution = premier_plus_proche(n)

    # Vérifie si la réponse est correcte
    if reponse == solution:
        print("[Gardien] > Bonne réponse ! Vous remportez une clé.")
        return True
    else:
        print("[Gardien] > Aïe, mauvaise réponse ! La réponse correcte était {}.".format(solution))
        return False


"""
[3.1.4] Fonction : épreuve de la roulette mathématique

Paramètres :
    Aucun

Renvois :
    (bool) : True si le joueur a répondu correctement, False sinon
"""
def epreuve_roulette_mathematique() -> bool:
    # Génère 5 nombres aléatoires entre 1 et 20
    nombres = []
    for i in range(5):
        nombre = randint(1, 20)
        nombres.append(nombre)

    # Choisit une opération aléatoire
    operation = choice(["addition", "soustraction", "multiplication"])

    # Effectue le calcul selon l'opération choisie
    if operation == "addition":
        resultat = 0
        for n in nombres:
            resultat += n
    elif operation == "soustraction":
        resultat = nombres[0]
        for i in range(1, len(nombres)):
            resultat -= nombres[i]
    elif operation == "multiplication":
        resultat = 1
        for n in nombres:
            resultat *= n

    print("[Jeu] > Nombres sur la roulette :", nombres)
    print("[Gardien] > Calculez le résultat en combinant ces nombres avec une {}.".format(operation))

    # Saisie sécurisée de l'utilisateur
    reponse_valide = False
    while not reponse_valide:
        reponse = input("[Joueur] > Votre réponse est : ")
        # Vérifie si la saisie est un entier positif
        if reponse.isdigit():
            reponse_valide = True
            reponse = int(reponse)
        else:
            print("[Jeu] > Veuillez entrer un nombre entier positif.")

    # Vérifie si la réponse est correcte
    if reponse == resultat:
        print("[Gardien] > Bonne réponse ! Vous remportez une clé.")
        return True
    else:
        print("[Gardien] > Aïe, mauvaise réponse ! La réponse correcte était {}.".format(resultat))
        return False


"""
[3.1.5] Fonction : sélectionne et exécute une épreuve aléatoire

Paramètres :
    Aucun

Renvois :
    (bool) : Résultat de l'épreuve sélectionnée
"""
def epreuve_math() -> bool:
    # Liste des épreuves mathématiques
    epreuves = [
        epreuve_math_factorielle,
        epreuve_math_premier,
        epreuve_roulette_mathematique
    ]

    # Sélectionne une épreuve aléatoire
    epreuve = choice(epreuves)
    # Exécute l'épreuve sélectionnée
    resultat = epreuve()

    return resultat
