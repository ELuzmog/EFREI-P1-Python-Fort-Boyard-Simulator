import random


# [3.2.1] Fonction : bonneteau
def bonneteau() -> bool:
    bonneteaux = ['A', 'B', 'C']
    essais_max = 2

    print("[Gardien] > Bienvenue dans l'incroyable jeu du Bonneteau !")
    print("[Gardien] > Vous avez {} essais pour deviner où se trouve la clé...".format(essais_max))
    print("[Gardien] > Les choix qui s'offrent à vous sont : {}\n".format(bonneteaux))

    for essai in range(1, essais_max + 1):
        bonneteau_avec_cle = random.choice(bonneteaux)

        print("[Jeu] > Tentative {}/{}".format(essai, essais_max))
        choix = input("[Joueur] > Choisissez un bonneteau parmi {} : ".format(bonneteaux)).upper()

        if not choix or choix not in bonneteaux:
            print("[Jeu] > Votre choix est invalide. Veuillez choisir entre A, B ou C.")
            print("[Jeu] > Il vous reste {} tentative(s).\n".format(essais_max - essai))
        else:
            if choix == bonneteau_avec_cle:
                print("[Gardien] > Bien joué ! Vous avez trouvé la clé sous le bonneteau. (Je dirais que vous n'avez eu que de la chance...)")
                return True
            else:
                print("[Gardien] > Dommage ! La clé n'était pas sous ce bonneteau...")

            print("[Jeu] > Il vous reste {} tentative(s).\n".format(essais_max - essai))

    print("[Gardien] > Vous avez utilisé tous vos essais. Vous avez perdu ! La prochaine fois sera sans doute la bonne...")
    print("[Jeu] > La clé était sous le bonneteau {}.".format(bonneteau_avec_cle))
    return False


# [3.2.2] Fonction : lancé des dés
def jeu_lance_des() -> bool:
    essais_max = 3
    print("[Gardien] > Bienvenue au jeu du lancer de dés ! (On croise les doigts pour que vous ne gagniez pas...)")
    print("[Jeu] > Le premier à obtenir un 6 remporte la partie. Vous avez {} essais en tout.\n".format(essais_max))

    for essai in range(1, essais_max + 1):
        print("[Jeu] > Essai {}/{}".format(essai, essais_max))

        input("[Joueur] > Appuyez sur la touche Entrée pour lancer vos dés...")
        des_joueur = (random.randint(1, 6), random.randint(1, 6))
        print("[Jeu] > Vos dés sont les suivants : {} et {}".format(des_joueur[0], des_joueur[1]))

        if 6 in des_joueur:
            print("[Gardien] > Félicitations ! Vous avez obtenu un 6 et remporté la partie ! (Je pense que vous avez triché...)")
            return True

        des_maitre = (random.randint(1, 6), random.randint(1, 6))
        print("[Jeu] > Les dés du maître du jeu sont les suivants : {} et {}".format(des_maitre[0], des_maitre[1]))

        if 6 in des_maitre:
            print("[Gardien] > Aïe, le maître du jeu a obtenu un 6. Vous avez perdu la partie... La prochaine fois sera la bonne !")
            return False

        print("[Jeu] > Aucun 6 obtenu pour cet essai... Passons au prochain essai ! \n")

    print("[Jeu] > Aucun joueur n'a obtenu un 6 après trois essais. C'est un match nul...")
    return False


# [3.2.3] Fonction : sélection aléatoire d'une épreuve
def epreuve_hasard() -> bool:

    epreuves = [
        bonneteau,
        jeu_lance_des
    ]

    epreuve = random.choice(epreuves)
    resultat = epreuve()

    return resultat
