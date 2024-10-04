# Projet Soudure TD3 groupe 3

Ce projet vise à prédire la qualité d'une soudure à partir d'un [jeu données](https://www.phase-trans.msm.cam.ac.uk/map/data/materials/welddb-b.html).

## Membre du groupe:
- **BOUAITA Rayane**
- **DAVID Erwan**
- **FAYNOT Guillaume**
- **TRIER Gabriel**

Récapitulatif des étapes :
    - Définir les variables pertinentes pour le scoring.
    - Identifier et comprendre le type de données manquantes (MCAR, MAR, MNAR).
    - Compléter les données manquantes (régression linéaire, KNN Imputation, etc.).
    - Normaliser les données (z-score ou min-max).
    - Créer le score de qualité (moyenne pondérée des variables sélectionnées).
    - Réduction de dimension supervisée (PLS ou ACP supervisée).
    - Encodage One-Hot pour les variables catégorielles.
    - Entraîner le modèle supervisé pour prédire le score.