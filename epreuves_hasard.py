"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Gestion des épreuves de hasard
"""


from random import randint, choice


"""
[3.2.1] Fonction : bonneteau

Paramètres :
    Aucun

Renvois :
    (bool) : True si le joueur a trouvé la clé, False sinon
"""
def bonneteau() -> bool:
    bonneteaux = ['A', 'B', 'C']
    essais_max = 2

    # Introduction au jeu
    print("[Gardien] > Bienvenue dans l'incroyable jeu du Bonneteau !")
    print("[Gardien] > Vous avez {} essais pour deviner où se trouve la clé...".format(essais_max))
    print("[Gardien] > Les choix qui s'offrent à vous sont : {}\n".format(bonneteaux))

    for essai in range(1, essais_max + 1):
        # Choix aléatoire du bonneteau contenant la clé
        bonneteau_avec_cle = choice(bonneteaux)

        # Affichage de la tentative en cours
        print("[Jeu] > Tentative {}/{}".format(essai, essais_max))
        choix = input("[Joueur] > Choisissez un bonneteau parmi {} : ".format(bonneteaux)).upper()

        # Vérification de la validité du choix
        if not choix or choix not in bonneteaux:
            print("[Jeu] > Votre choix est invalide. Veuillez choisir entre A, B ou C.")
            print("[Jeu] > Il vous reste {} tentative(s).\n".format(essais_max - essai))
        else:
            # Vérification si le joueur a trouvé la clé
            if choix == bonneteau_avec_cle:
                print("[Gardien] > Bien joué ! Vous avez trouvé la clé sous le bonneteau. (Je dirais que vous n'avez eu que de la chance...)")
                return True
            else:
                print("[Gardien] > Dommage ! La clé n'était pas sous ce bonneteau...")

            print("[Jeu] > Il vous reste {} tentative(s).\n".format(essais_max - essai))

    # Fin du jeu si le joueur a utilisé tous ses essais
    print("[Gardien] > Vous avez utilisé tous vos essais. Vous avez perdu ! La prochaine fois sera sans doute la bonne...")
    print("[Jeu] > La clé était sous le bonneteau {}.".format(bonneteau_avec_cle))
    return False


"""
[3.2.2] Fonction : lancer des dés

Paramètres :
    Aucun

Renvois :
    (bool) : True si le joueur obtient un 6 avant le maître du jeu, False sinon
"""
def jeu_lance_des() -> bool:
    essais_max = 3
    # Introduction au jeu
    print("[Gardien] > Bienvenue au jeu du lancer de dés ! (On croise les doigts pour que vous ne gagniez pas...)")
    print("[Jeu] > Le premier à obtenir un 6 remporte la partie. Vous avez {} essais en tout.\n".format(essais_max))

    for essai in range(1, essais_max + 1):
        # Affichage de l'essai en cours
        print("[Jeu] > Essai {}/{}".format(essai, essais_max))

        # Lancer des dés pour le joueur
        input("[Joueur] > Appuyez sur la touche Entrée pour lancer vos dés...")
        des_joueur = (randint(1, 6), randint(1, 6))
        print("[Jeu] > Vos dés sont les suivants : {} et {}".format(des_joueur[0], des_joueur[1]))

        # Vérifie si le joueur obtient un 6
        if 6 in des_joueur:
            print("[Gardien] > Félicitations ! Vous avez obtenu un 6 et remporté la partie ! (Je pense que vous avez triché...)")
            return True

        # Lancer des dés pour le maître du jeu
        des_maitre = (randint(1, 6), randint(1, 6))
        print("[Jeu] > Les dés du maître du jeu sont les suivants : {} et {}".format(des_maitre[0], des_maitre[1]))

        # Vérifie si le maître du jeu obtient un 6
        if 6 in des_maitre:
            print("[Gardien] > Aïe, le maître du jeu a obtenu un 6. Vous avez perdu la partie... La prochaine fois sera la bonne !")
            return False

        print("[Jeu] > Aucun 6 obtenu pour cet essai... Passons au prochain essai ! \n")

    # Match nul si aucun joueur n'obtient un 6
    print("[Jeu] > Aucun joueur n'a obtenu un 6 après trois essais. C'est un match nul...")
    return False


"""
[3.2.3] Fonction : sélection aléatoire d'une épreuve

Paramètres :
    Aucun

Renvois :
    (bool) : Résultat de l'épreuve sélectionnée (True si réussie, False sinon)
"""
def epreuve_hasard() -> bool:
    # Liste des épreuves de hasard disponibles
    epreuves = [
        bonneteau,
        jeu_lance_des
    ]

    # Sélection aléatoire d'une épreuve
    epreuve = choice(epreuves)
    # Exécution de l'épreuve sélectionnée
    resultat = epreuve()

    return resultat
