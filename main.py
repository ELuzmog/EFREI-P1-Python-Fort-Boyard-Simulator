import fonctions_utiles as fu
import enigme_pere_fouras as epf
import epreuve_finale as ef

def jeu():
    fu.introduction()
    equipe = fu.composer_equipe()

    while fu.nombre_cle(equipe) < 3:
        fu.menu_epreuves()
        fu.choisir_joueur()
        equipe[0]["cles_gagnees"] += 1

    ef.salle_De_Tresor()


if __name__ == "__main__":
    jeu()