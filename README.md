# Fort Boyard Simulator

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Sans dépendance](https://img.shields.io/badge/d%C3%A9pendances-aucune-2ea44f?style=flat-square)
![Licence MIT](https://img.shields.io/badge/licence-MIT-lightgrey?style=flat-square)

Fort Boyard dans le terminal : compose une équipe, gagne trois clés, puis trouve le mot-code de la salle du trésor.

Projet de Python de 1re année à l'EFREI (novembre et décembre 2024).

## Les épreuves

```mermaid
graph LR
    E[Équipe] --> M[Choix de l'épreuve]
    M --> R{Réussie ?}
    R -->|non| M
    R -->|oui, une clé| K{3 clés ?}
    K -->|non| M
    K -->|oui| T[Salle du trésor]
```

| Épreuve | Contenu |
|---|---|
| Mathématiques | Factorielle, plus petit nombre premier supérieur ou égal à un nombre, ou roulette, au hasard |
| Hasard | Bonneteau ou lancer de dés, au hasard |
| Logique | Bataille navale contre le maître du jeu |
| Père Fouras | Une énigme tirée parmi 48 |

Dans la salle du trésor, l'équipe reçoit trois indices et dispose de trois essais. Chaque erreur donne un indice de plus. Le déroulement de la partie est enregistré dans `output/historique.txt`.

## Jouer

Python 3.12 suffit, il n'y a rien à installer.

```bash
git clone https://github.com/ELuzmog/EFREI-P1-Python-Fort-Boyard-Simulator.git
cd EFREI-P1-Python-Fort-Boyard-Simulator
python3 main.py
```

## Qui a fait quoi

| | Fichiers |
|---|---|
| Joseph Pham | `epreuves_mathematiques.py`, `epreuves_hasard.py`, `epreuves_logiques.py`, `main.py` |
| Calixte Mansion | `enigme_pere_fouras.py`, `epreuve_finale.py`, `fonctions_utiles.py`, `main.py` |

Code sous licence [MIT](LICENSE).
