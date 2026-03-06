# 1. Approche globale

Je diviserais le systeme en 6 etapes

## Etape 1 : Importation d'image et nettoyage
Réception de l'image et réduction du bruit (lissage) pour eviter d'avoir trop de nuances de couleurs inutiles
## Etape 2 : Analyse de l'image
Choisir un modele qui permet d'analyser l'image par pixels pour identifier les differentes couleurs presentes

## Etape 3 : Regroupement des couleurs
On regroupe les pixels ayant la méme couleur

## Etape 4 : Calcul de surface
Des fonctions permet de compter le nombre de pixels pour chaque couleur pour estimer la surface à border

## Etape 5 : Calcul de ressources 

A partir de la resulta de la calcul de la surface dans l'etape 4 le système peut estimer :
- la quantite de fil necessaire
- le temps de broderie
- le cout approximatif

## Etape 6 : Affichage de résultat

Le systeme doit afficher :
 -la liste des couleurs
 - la surface associée à chaque couleur
 - les estimations

# 2. Modèle de données

## ProjetBroderie

| Champ         | Type   | Description           |
| ------------- | ------ | --------------------- |
| id            | int    | identifiant du projet |
| image_path    | string | chemin de l'image     |
| date_creation | date   | date de création      |

relation : un ProjetBroderie possede plusieur couleurs

## Couleur

| Champ        | Type   | Description       |
| ------------ | ------ | ----------------- |
| id           | int    | identifiant       |
| code_couleur | string | code RGB ou HEX   |
| nom          | string | nom de la couleur |

Un couleur appartient a un projet

## SurfaceCouleur

| Champ          | Type  | Description       |
| -------------- | ----- | ----------------- |
| id             | int   | identifiant       |
| couleur_id     | int   | référence couleur |
| surface_pixels | int   | nombre de pixels  |
| surface_cm     | float | surface estimée   |

## Configuration

| Champ          | Type   | Description         |
| -------------- | ------ | ------------------- |
| id             | int    | identifiant         |
| densite_points | float  | densité de broderie |
| type_fil       | string | type de fil utilisé |

# 3. Obstacles potentiels et risques  

## Qualité et taille  de l'image 
Difficile de detecter les couleurs , le traitement peut etre lent

on peut redimensionner l'image, nettoyer les images pour reduire le bruit, reduire la resolution, analyse de l'image par bloc

## Couleurs très proches

les systeme peuvent etres confondues

on peut utiliser un seuil de difference de couleur ou regrouper les couleurs proches

## Precision de calcul de la surface
on peut avoir une difficulte lors de la calcul de la surface a partir de pixel

on peut utiliser une conversion pixel