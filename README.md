# Projet Soudure TD3 groupe 3

Ce projet vise à prédire la qualité d'une soudure à partir d'un [jeu données](https://www.phase-trans.msm.cam.ac.uk/map/data/materials/welddb-b.html).

## Membre du groupe:
- **BOUAITA Rayane**
- **DAVID Erwan**
- **EL ATANI Pierre**
- **FAYNOT Guillaume**
- **TRIER Gabriel**

## Intérogations :
- Comment gérer les "faux" doublons ? Je propose une idée, On remarque que les concentratiosn et conditions de soudures sont identiques pour les soudures avec le même ID. Cependant, les valeurs des tests sont différentes/manquantes. Je propose que pour une soudure avec un ID donné, et plsu de deux occurences, on remplace par la moyenne des valeurs de tests pour chaque feature. On garde qu'une occurence de chaque ID. 
- Comment gérer les valeurs manquantes de Yield Strenght ? IMO (je me trompe surement), je ne comprend pas l'interet d'inpute les données manqunates de la target value avec un algo de ML. Ca revient à faire de la prédiction de la target value, on anticipe la tâche finale. On peut différencier un algo qui a pour but de prédire une target value et un algo qui a pour but de compléter des données manquantes. Dans ce cas, l'algo de complétion de données manquantes à pour but d'améliorer la qualité des données, et non de prédire la target value. Je trouve que ca revient sensiblement au même. je me trompe surement. 