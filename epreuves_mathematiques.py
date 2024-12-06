import random


# [3.1.1] Fonction : calcule la factorielle de n
def factorielle(n) -> bool:
    resultat = 1
    for i in range(1, n + 1):
        resultat *= i
    return resultat

# [3.1.1] Fonction : épreuve mathématique de la factorielle
def epreuve_math_factorielle() -> bool:
    n = random.randint(1, 10)
    print("[Gardien] > Êtes-vous prêt ? C'est l'heure de l'épreuve de Mathématiques ! Calculer la factorielle de {}.".format(n))

    reponse = int(input("[Joueur] > Votre réponse est : "))

    if reponse == factorielle(n):
        print("[Gardien] > Bonne réponse ! Vous remportez une clé.")
        return True
    else:
        print("[Gardien] > Aïe, mauvaise réponse ! La réponse correcte était {}.".format(factorielle(n)))
        return False

# [3.1.3] Fonction : vérifier si un nombre est premier
def est_premier(n) -> bool:
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# [3.1.3] Fonction : trouver le premier nombre premier supérieur ou égal à n
def premier_plus_proche(n) -> int:
    while not est_premier(n):
        n += 1
    return n

# [3.1.3] Fonction : épreuve mathématique des nombres premiers
def epreuve_math_premier() -> int:
    n = random.randint(10, 20)
    print("[Gardien] > Êtes-vous prêt ? C'est l'heure de l'épreuve de Mathématiques ! Trouver le nombre premier supérieur ou égal à {}.".format(n))

    reponse = int(input("[Joueur] > Votre réponse : "))

    solution = premier_plus_proche(n)

    if reponse == solution:
        print("[Gardien] > Bonne réponse ! Vous remportez une clé.")
        return True
    else:
        print("[Gardien] > Aïe, mauvaise réponse ! La réponse correcte était {}.".format(solution))
        return False


# [3.1.4] Fonction : épreuve de la roulette mathématique
def epreuve_roulette_mathematique() -> bool:
    nombres = []
    for i in range(5):
        nombre = random.randint(1, 20)
        nombres.append(nombre)

    operation = random.choice(["addition", "soustraction", "multiplication"])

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

    reponse = int(input("[Joueur] > Votre réponse : "))

    if reponse == resultat:
        print("[Gardien] > Bonne réponse ! Vous remportez une clé.")
        return True
    else:
        print("[Gardien] > Aïe, mauvaise réponse ! La réponse correcte était {}.".format(resultat))
        return False


# [3.1.5] Fonction : sélectionne et exécute une épreuve aléatoire
def epreuve_math() -> bool:
    epreuves = [
        epreuve_math_factorielle,
        epreuve_math_premier,
        epreuve_roulette_mathematique
    ]

    epreuve = random.choice(epreuves)
    resultat = epreuve()

    return resultat