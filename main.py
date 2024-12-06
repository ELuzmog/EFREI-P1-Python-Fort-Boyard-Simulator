import epreuves_mathematiques as em
import epreuves_hasard as eh
import epreuves_logiques as el
import enigme_pere_fouras as epf
import epreuve_finale as ef
import fonctions_utiles as fu

def jeu():
    fu.introduction()
    equipe = fu.composer_equipe()
    nombre_joueur = len(equipe)

    while fu.nombre_cle(equipe) < 3:
        print("Nombre de clé:", fu.nombre_cle(equipe))
        numero_epreuve = fu.menu_epreuves()

        joueur_choisi = fu.choisir_joueur(equipe)

        if numero_epreuve == 1:
            epreuve_reussie = em.epreuve_math()
        elif numero_epreuve == 2:
            epreuve_reussie = eh.epreuve_hasard()
        elif numero_epreuve == 3:
            epreuve_reussie = el.jeu_bataille_navale()
        elif numero_epreuve == 4:
            epreuve_reussie = epf.enigme_pere_fouras()

        if epreuve_reussie:
            equipe[joueur_choisi-1]['cles_gagnees'] += 1

    ef.salle_De_Tresor()

if __name__ == "__main__":
    jeu()
