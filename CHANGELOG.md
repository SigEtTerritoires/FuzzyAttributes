# Journal des modifications

Toutes les modifications notables du plugin **FuzzyAttributes** sont documentées ici.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/) et le projet suit le versionnage sémantique (SemVer).

## [Unreleased]

---
## [3.0.2] – À publier

### Modifié
- Amélioration du laboratoire des agrégateurs avec la prise en charge des opérateurs asymétriques à cinq chiffres.
- Adaptation dynamique du panneau explicatif selon la famille d'opérateurs sélectionnée.
- Affichage des explications relatives aux codes asymétriques avant l'ouverture de la fenêtre de saisie du code.
- Restauration automatique de l'explication initiale lorsque la saisie d'un code asymétrique est annulée.

## [3.0.1] – 2026-12-22

Cette version harmonise les fonctions utilisées par les agrégations vectorielles et raster.

### Modifié
- Harmonisation des fonctions mathématiques utilisées par l'agrégation vectorielle et l'agrégation raster.
- Intégration dans le traitement raster des familles d'opérateurs historiques, améliorés, triangulés et asymétriques.
- Conservation du dialogue raster à cinq questions et de son codage à cinq chiffres.
- Conservation des mécanismes raster existants de gestion des dimensions, emprises, alignements et rééchantillonnage.

## [3.0.0] – 2026-12-21

Cette version apporte une évolution majeure du module **Fuzzy Aggregation** : réexamen des fonctions historiques, nouvelles variantes, interpolation triangulée, contrôles mathématiques renforcés et laboratoire d'analyse et de comparaison.

### Ajouté
- **Laboratoire des agrégateurs** permettant d'explorer et de comparer les opérateurs d'agrégation.
- Prise en charge, dans le laboratoire, de trois familles d'opérateurs : fonctions historiques, six fonctions particulières avec leur nouvelle implémentation, et variantes triangulées.
- Comparaison de deux opérateurs avec visualisations 2D et 3D, carte des écarts et indicateurs statistiques (écart maximal, écart moyen et RMSE).
- Présentation des propriétés et diagnostics des opérateurs, notamment les ancres, les bornes, la symétrie et la monotonie.
- **Nouveau format de code asymétrique à cinq chiffres**, définissant cinq valeurs d'ancrage. Les valeurs aux coins (0,0) et (1,1) sont fixées respectivement à 0 et 1.
- Génération de variantes par interpolation barycentrique linéaire sur une triangulation de Delaunay.
- Validation analytique de la monotonie sur chaque triangle de la triangulation.

### Modifié
- Réorganisation et clarification des familles de fonctions d'agrégation proposées dans les dialogues et dans le laboratoire.
- Extension du dialogue de paramétrage des agrégations asymétriques : ajout d'un cinquième critère et prise en compte de ce critère dans la génération de la fonction.
- Conservation du format historique à quatre chiffres pour les fonctions asymétriques, afin de préserver la compatibilité avec les codes existants.
- Conservation des fonctions historiques et de leur comportement : les nouvelles implémentations et les variantes triangulées sont proposées séparément.
- Ajout de 44 variantes triangulées aux fonctions historiques pour lesquelles cette méthode est applicable.
- Amélioration de la présentation du laboratoire : surfaces 3D agrandies, graphiques plus lisibles, indicateurs séparés et carte des écarts conservée sur toute la largeur.
- Adaptation de la fenêtre du laboratoire à la taille disponible de l'écran ; le défilement est limité au panneau de résultats lorsque nécessaire, tandis que les paramètres et le bouton de fermeture restent accessibles.
- Extension de l'internationalisation aux textes du laboratoire et aux nouveaux éléments des dialogues (français, anglais, espagnol et portugais).

### Contrôles et fiabilité
- Analyse exhaustive des 3 125 combinaisons de codes asymétriques à cinq chiffres.
- Mise en place de contrôles analytiques des dérivées partielles sur les triangles afin de détecter les violations de monotonie selon chacun des deux critères.
- Refus des codes produisant une fonction non monotone : une fonction qui échoue à la validation ne doit pas être proposée ni utilisée pour lancer une agrégation.
- Vérification du respect des valeurs d'ancrage, de la continuité de l'interpolation et des bornes [0,1].
- Les fonctions triangulées utilisent une interpolation convexe, qui maintient les valeurs interpolées dans l'intervalle défini par les valeurs aux sommets.

### Corrigé
- Correction de comportements incorrects détectés lors de l'analyse des fonctions historiques et de leurs variantes.
- Renforcement des contrôles afin qu'un code non monotone soit effectivement rejeté avant la création de la couche résultat.
- Amélioration de la gestion des diagnostics et des messages de validation dans les dialogues d'agrégation.

---

## [2.1.0] - 2025-10-04

### Ajouté
- **Nouveaux modules raster :**
  - **FuzzyRaster** : applique une transformation floue sur les valeurs d'un raster monobande.
  - **Raster Aggregation** : réalise l'agrégation floue de deux rasters avec fonctions d'agrégation paramétrables.
  - **Classes → Fuzzy** : reclassifie un raster catégoriel selon une table de correspondance (CSV) pour obtenir un raster flou.
- Génération automatique du nom de raster de sortie (`fzy_...`) avec gestion des conflits (écrasement ou renommage automatique).
- Enregistrement des métadonnées `.fzy` associées aux rasters créés.
- Support complet **Qt6 / PyQt6 / QGIS ≥ 3.38**.
- Unification du système de traduction (FR, EN, ES, PT).

### Modifié
- Menus réorganisés pour regrouper les outils flous **Vecteur** et **Raster**.
- Harmonisation des dialogues et de la logique d'exécution des traitements raster/vecteur.
- Interface utilisateur modernisée avec des contrôles cohérents entre les trois modules.

### Corrigé
- Problèmes d'affichage liés à l'adaptation Qt6.
- Gestion correcte des fichiers en écriture et des chemins relatifs sous Windows/Linux.
- Nettoyage du code et suppression d'importations obsolètes.

---

## [2.0.0] - 2025-09-16

### Ajouté
- Compatibilité avec **Qt6** et **PyQt6**.
- Mise à jour des importations PyQt pour Qt6.
- Ajustements pour l'API Qt6 (widgets, signaux/slots).

### Modifié
- Interface adaptée aux nouvelles conventions Qt6.

### Corrigé
- Ajustements mineurs pour éviter les avertissements de dépréciation.

---

## [1.4.0] - 2025-09-04

### Ajouté
- Deux symbologies possibles pour la couche résultante : symbole gradué ou rampe de couleur.
- Ajout d'une rampe « above and below ».
- Option pour définir une symbologie par défaut (GeoPackage ou PostGIS).

---

## [1.3.1] - 2025-08-31

### Ajouté
- Transformation floue des attributs texte codés.

### Corrigé
- Divers correctifs mineurs dans les dialogues.

---

## [1.2.0] - 2025-08-26

### Ajouté
- Gestion des données **PostGIS** comme fichiers source.
- Validation des paramètres numériques des fonctions floues.
- Affichage de la couche résultat avec une symbologie graduée.

### Modifié
- Bouton *Annuler* remplacé par *Fermer* dans les dialogues.
- Traductions mises à jour (FR, EN, ES, PT).

### Corrigé
- Divers correctifs d'affichage et de logique interne.

---

## [1.0.5] - 2025-08-27

### Ajouté
- Symbologie graduée par défaut pour la couche résultante.

---

## [1.0.2] - 2025-08-19

### Ajouté
- Vérification de cohérence des fonctions d'agrégation floue :
  - Avertissement en cas de combinaison incohérente.
  - Possibilité de confirmer ou d'annuler le traitement.

### Modifié
- Amélioration de la stabilité et de la compatibilité linguistique.
- Mise à jour des traductions (FR, EN, ES, PT).

### Corrigé
- Bug d'appel à `updateFunctionPreview()` corrigé.

---

## [1.0.1] - 2025-08-13

### Corrigé
- Affichage correct des images de fonctions floues dans toutes les langues.
- Amélioration du mapping interne pour compatibilité avec les traductions.

---

## [1.0.0] - 2025-08-10

### Ajouté
- Première version publiée sur le dépôt QGIS.
- Conversion d'attributs numériques en valeurs floues.
- Fonctions d'appartenance : linéaire croissante, linéaire décroissante, triangulaire, trapézoïdale, sigmoïde (S/Z), gaussienne.
