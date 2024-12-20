# Fort Boyard Simulator

- [Présentation Générale](#présentation-générale)
- [Documentation technique](#documentation-technique)
- [Journal de Bord](#journal-de-bord)
- [Répartition des Tâches](#répartition-des-tâches)

<details>
 <summary>Sommaire</summary>
 <ul>
  <li><a href="#présentation-générale">Présentation Générale</a></li>
  <li><a href="#documentation-technique">Documentation technique</a></li>
  <li><a href="#journal-de-bord">Journal de Bord</a></li>
  <li><a href="#répartition-des-tâches">Répartition des Tâches</a></li>
 </ul>
</details>

## Présentation Générale :

* ### Fort Boyard Simulator : Défis, Épreuves et Trésor à la Clé

* ### Contributeurs :
  * Joseph PHAM
  * Calixte MANSION

* ### Description :
  * Ce projet est une simulation inspirée de l'émission "Fort Boyard", où les joueurs participent à différentes épreuves pour récolter des clés. L'objectif final est d'accéder à la salle du trésor après avoir réussi les épreuves proposées.

* ### Fonctionnalités Principales :
  * Épreuves Mathématiques : Epreuve de la Factorielle, Epreuve des Nombres Premiers, Epreuve de la Roulette Mathématique & Fonction pour la sélection aléatoire d'une épreuve
  * Épreuves de Hasard : Bonneteau, Lancer de dés & Fonction pour la sélection aléatoire d'une épreuve 
  * Épreuves Logiques : Jeu de bataille navale
  * Énigmes du Père Fouras
  * Épreuve Finale

* ### Fonctionnalités Principales :
  * Langage : ![Static Badge](https://img.shields.io/badge/Python-3.12-blue)  
  * Bibliothèques : random, json

* ### Installation :
  * Télécharger le dépôt Git :
  * `git clone https://github.com/ELuzmog/pyfort-pham-mansion-a`

* ### Utilisation :
  * Dans un terminal
    * Se rendre dans le dossier cloné  
    * `cd pyfort-pham-mansion-a`
  * Exécuter le programme
    * `python3 main.py`

  * Dans PyCharm
    *  Ouvrir le dossier cloné dans l'environnement de travail
    *  Lancé le programme `main.py` avec la flèche verte

  * Éventuellement, des exemples de commandes ou des cas d'utilisation :
  * Suivez les instructions affichées dans le terminal pour :  
    * Composer une équipe  
    * Participer aux épreuves  
    * Accéder à la salle du trésor  

## Docmumentation Technique :

## Journal de Bord :

### Chronologie du Projet :

| Date | Description |
| --- | --- |
| 28/11/2024 | Création initial du répertoire sur GitHub |
| 29/11/2024 | Création, Développement et Concrétisation de la partie enigme_pere_fouras.py ; Création et Développement de la partie epreuves_mathematiques.py ;
| 30/11/2024 | Développement et Concrétisation de la partie epreuves_mathematiques.py |
| 01/12/2024 | Création et Développement de la partie epreuves_hasard.py |
| 02/12/2024 | Développement et Concrétisation de la partie epreuves_hasard.py + Création et Développement de la partie epreuves_logiques.py avec le jeu de la bataille navale |
| 03/12/2024 | Développement et Concrétisation de la partie fonction_utiles.py, epreuve_finale.py, main.py |
| 04/12/2024 | Première version de main.py sans l'épreuve logique, update de tous les fichiers pour mettre les chaînes de caractères en .format() |
| 12/12/2024 | Ajout de commentaires sur l'ensemble du projet afin de faciliter la compréhension du code |
| 20/12/2024 | Ajout de la saisie sécurisée pour epreuves_mathematiques.py, epreuves_hasard.py, enigme_pere_fouras.py, epreuve_finale.py |

### Répartition des Tâches :
Joseph : epreuves_mathematiques.py, epreuves_hasard.py, epreuves_logiques.py, main.py ;  
Calixte : enigme_pere_fouras.py, epreuve_finale.py, fonctions_utiles.py, main.py ;

## Tests et Validation :

### Stratégies de Test :
