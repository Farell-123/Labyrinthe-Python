# 🧩 Jeu du Labyrinthe – Python (Pygame & Tkinter)

Jeu de **labyrinthe interactif** développé en **Python**, combinant **Tkinter** (menu de sélection) et **Pygame** (jeu principal).

Le joueur doit trouver la sortie du labyrinthe, avec la possibilité d’obtenir une **aide automatique** grâce à l’algorithme **A\***.

---

## 🎮 Fonctionnalités

- Menu de sélection de difficulté (Tkinter)
- Génération aléatoire de labyrinthes
- Tailles disponibles :
  - 5x5, 6x6, 7x7, 8x8
  - 25x25, 55x55, 91x91 (mode défi)
- Déplacements clavier :
  - Z : haut
  - S : bas
  - Q : gauche
  - D : droite
- Aide automatique avec la touche **E** (chemin optimal)
- Détection de victoire
- Affichage graphique fluide

---

## 🤖 Algorithmes utilisés

- **DFS (Depth First Search)**  
  → Génération des labyrinthes
- **A\***  
  → Recherche du chemin optimal vers la sortie

---

## 🛠️ Technologies utilisées

- Python 3
- Tkinter (menu graphique)
- Pygame (affichage et gameplay)
- Structures de données :
  - PriorityQueue
  - Listes et dictionnaires

---

## ▶️ Lancer le jeu

### Prérequis
- Python 3 installé
- Pygame installé

```bash
pip install pygame
