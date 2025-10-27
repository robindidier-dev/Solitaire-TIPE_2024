# Étude de la solubilité et résolution informatisée de plateaux de Solitaire

## Contexte du Projet

Ce dépôt présente les travaux menés dans le cadre d'un TIPE (Travaux d'Initiative Personnelle Encadrés) : **« Étude de la solubilité et résolution informatisée de plateaux de *Solitaire* »**.

L'objectif principal est de déterminer **dans quelle mesure les outils de la théorie mathématique du *Solitaire* permettent d'optimiser informatiquement la recherche d'une solution pour un plateau donné, et sinon de réfuter sa solubilité.**

**Ce README est une synthèse**. Les transparents, commentaires avec les résultats et code Python sont disponibles dans ce dépôt. 

### 1.1. Invariants Algébriques

| Outil | Description | Principe d'Élagage | 
 | ----- | ----- | ----- | 
| **Groupe de Klein** $K_4$ | Utilisation du groupe commutatif $K_4$, isomorphe à $(\mathbb{Z}/2\mathbb{Z})^2$, pour assigner une valeur $M(k)$ à chaque case. L'invariant $M(P) = \prod_{k \in C} Elem(k)$ (où $C$ est l'ensemble des cases non vides) doit rester constant (égal à l'élément neutre). | Un plateau $P$ est insoluble si $M(P) \neq M(P_{but})$. Ce test est effectué une unique fois en amont. | 
| **Fonctions *Pagoda*** | Définition de fonctions $Pag(P) = \sum_{k \in C} Val(k)$ où $Val(k)$ est une valeur entière assignée à la case $k$. On démontre que la fonction *Pagoda* est **décroissante** après chaque coup valide. | Un plateau $P$ est insoluble si $Pag(P) < Pag(P_{but})$. Ce test est effectué à chaque itération du *backtracking*. | 

### 1.2. Algorithme de Résolution

L'approche adoptée est un algorithme de **recherche récursive par *backtracking***.

1. **Pré-filtre (Test de Klein) :** Le test de Klein est effectué sur la configuration initiale. S'il échoue, l'algorithme est immédiatement arrêté.

2. **Élagage (Tests Pagoda) :** À chaque appel récursif sur un nouveau plateau $P'$, les tests *Pagoda* sont appliqués pour vérifier si l'exploration de cette branche est pertinente.

## 2. Résultats et Gains en Performance

Les outils mathématiques ont permis des gains d'efficacité notables, mesurés par des analyses statistiques sur la résolution du plateau en croix.

### 2.1. Efficacité du Test de Klein

* Sur un échantillon de 500 000 plateaux générés aléatoirement (avec 1 à 32 pions), seulement 6,25% des configurations initiales respectent la condition d'invariance de Klein.

* **Conséquence :** Le test de Klein permet de filtrer près de $94\%$ des problèmes avant même de lancer la recherche coûteuse par *backtracking*.

### 2.2. Efficacité des Fonctions Pagoda

L'utilisation de cinq fonctions *Pagoda* simultanément pour l'élagage récursif a permis de :

| Métrique (Plateaux Solubles) | Avec Fonctions *Pagoda* | Sans Optimisation *Pagoda* | 
 | ----- | ----- | ----- | 
| **Temps Moyen de Résolution** | **3,54 s** | 12,02 s | 
| **Écart-type** | **0,77 s** | 63,32 s | 

**Conclusion :** Les fonctions *Pagoda* réduisent drastiquement le temps de résolution moyen et, plus important encore, **uniformisent** ces temps (division de l'écart-type par $\approx 80$).

## 3. Analyse de Complexité et Limites

Malgré ces optimisations, la résolution du Solitaire est intrinsèquement liée à un problème difficile en informatique théorique.

### 3.1. NP-Complétude

Une généralisation du jeu du Solitaire à une grille de taille $n \times n$ a été prouvée **NP-complète** par réduction au problème de l'existence d'un cycle hamiltonien dans un graphe planaire orienté.

* **Implication :** Le problème de décision (*Existe-t-il une séquence de coups valides ?*) est au moins aussi difficile que tous les problèmes de la classe NP (tels que le problème SAT ou le cycle hamiltonien).

* Sauf si $P = NP$, cela justifie l'absence d'un algorithme déterministe en temps polynomial et légitime l'approche par **backtracking avec élagage heuristique**, qui vise à améliorer l'efficacité sans garantir la complexité optimale.

## 4. Perspectives

Plusieurs pistes d'amélioration sont envisageables :

1. **Implémentation de davantage de fonctions *Pagoda*** pour affiner l'élagage, notamment pour le plateau octogonal où la résolution reste parfois lente.

2. **Génération automatique de fonctions *Pagoda*** : Développer un autre algorithme de *backtracking* pour générer des fonctions *Pagoda* adaptées à n'importe quelle forme de plateau, en exploitant les propriétés de construction des fonctions.
