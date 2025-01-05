"""
Fort Boyard Simulator
Joseph PHAM & Calixte MANSION
Programme principal
"""

import epreuves_mathematiques as em
import epreuves_hasard as eh
import epreuves_logiques as el
import enigme_pere_fouras as epf
import epreuve_finale as ef
import fonctions_utiles as fu


"""
Fonction : jeu

Paramètres :
    Aucun

Renvois :
    Aucun

Description :
    Gère le déroulement global du jeu Fort Boyard Simulator.
"""
def jeu():
    # Affiche l'introduction et initialise l'équipe
    fu.introduction()
    equipe = fu.composer_equipe()
    nombre_joueur = len(equipe)

    fu.enregistrer_historique("------===[ COMPOSITION DES EQUIPES ]===------")
    fu.enregistrer_historique("Nombre de joueurs : {}".format(str(nombre_joueur)))

    # Ajoute chaque membre de l'équipe dans l'historique
    for i in range(nombre_joueur):
        fu.enregistrer_historique("JOUEUR N°{}".format(i+1))
        for cle, val in equipe[i].items():
            fu.enregistrer_historique("{} : {}".format(cle, str(val)))

    fu.enregistrer_historique("------===[ DEROULEMENT DE LA PARTIE ]===------")
    # Boucle principale : continue tant que l'équipe n'a pas obtenu 3 clés
    while fu.nombre_cle(equipe) < 3:
        print("Nombre de clé:", fu.nombre_cle(equipe))

        # Menu des épreuves
        numero_epreuve = fu.menu_epreuves()

        # Sélection du joueur pour effectuer l'épreuve
        joueur_choisi = fu.choisir_joueur(equipe)
        nom_joueur_choisi = equipe[joueur_choisi-1]["nom"]

        fu.enregistrer_historique("{} est choisi pour l'épreuve numéro {}.".format(nom_joueur_choisi, str(numero_epreuve)))

        # Lancement de l'épreuve en fonction du choix
        if numero_epreuve == 1:
            epreuve_reussie = em.epreuve_math()
        elif numero_epreuve == 2:
            epreuve_reussie = eh.epreuve_hasard()
        elif numero_epreuve == 3:
            epreuve_reussie = el.jeu_bataille_navale()
        elif numero_epreuve == 4:
            epreuve_reussie = epf.enigme_pere_fouras()

        # Si l'épreuve est réussie, le joueur gagne une clé
        if epreuve_reussie:
            equipe[joueur_choisi-1]['cles_gagnees'] += 1
            fu.enregistrer_historique("{} a réussi l'épreuve".format(nom_joueur_choisi))
        else:
            fu.enregistrer_historique("{} a échoué l'épreuve".format(nom_joueur_choisi))

        fu.enregistrer_historique("Nombre de clés gagnées par {} : {}".format(nom_joueur_choisi, str(equipe[joueur_choisi-1]['cles_gagnees'])))

    # Lorsque l'équipe obtient 3 clés, passage à la salle du trésor
    ef.salle_De_Tresor()
    fu.enregistrer_historique("------===[ FIN DE LA PARTIE ]===------")


"""
Point d'entrée principal du programme

Description :
    Exécute la fonction principale 'jeu()' si le script est lancé directement.
"""
if __name__ == "__main__":
    init(autoreset=True) # Reset la couleur à chaque fin de chaîne de caractères
    jeu()
