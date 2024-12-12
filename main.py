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

    # Boucle principale : continue tant que l'équipe n'a pas obtenu 3 clés
    while fu.nombre_cle(equipe) < 3:
        print("Nombre de clé:", fu.nombre_cle(equipe))

        # Menu des épreuves
        numero_epreuve = fu.menu_epreuves()

        # Sélection du joueur pour effectuer l'épreuve
        joueur_choisi = fu.choisir_joueur(equipe)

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

    # Lorsque l'équipe obtient 3 clés, passage à la salle du trésor
    ef.salle_De_Tresor()


"""
Point d'entrée principal du programme

Description :
    Exécute la fonction principale 'jeu()' si le script est lancé directement.
"""
if __name__ == "__main__":
    jeu()
