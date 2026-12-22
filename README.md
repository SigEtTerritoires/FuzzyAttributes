# FuzzyAttributes QGIS Plugin

![version](https://img.shields.io/badge/version-3.0.0-blue)  
![QGIS](https://img.shields.io/badge/QGIS-3.40%2B%20%7C%204.x-green)  
![Qt](https://img.shields.io/badge/Qt-6.x-lightgrey)  
![license](https://img.shields.io/badge/license-GPL--3.0-blue)  
![status](https://img.shields.io/badge/status-active-brightgreen)

---

## 📑 -Table of Contents-

- [Description](#description)  
- [Features](#-features)  
- [Installation](#-installation)  
- [Usage Overview](#️-usage-overview)  
  - [1️⃣ Fuzzy Transformation (Vector)](#1️⃣-fuzzy-transformation-vector)  
  - [2️⃣ Text → Fuzzy Mapping](#2️⃣-text--fuzzy-mapping)  
  - [3️⃣ Vector Aggregation](#3️⃣-vector-aggregation)  
  - [4️⃣ Raster Fuzzification (New)](#4️⃣-raster-fuzzification-new)  
  - [5️⃣ Raster Aggregation (New)](#5️⃣-raster-aggregation-new)  
  - [6️⃣ Classes → Fuzzy (New)](#6️⃣-classes--fuzzy-new)  
  - [7️⃣ Aggregation Laboratory (New in 3.0)](#7️⃣-aggregation-laboratory-new-in-30)  
- [About Fuzzy Aggregation Functions](#-about-fuzzy-aggregation-functions)  
- [File Outputs](#-file-outputs)  
- [Translations](#-translations)  
- [Development Notes](#-development-notes)  
- [License](#-license)  
- [Contributing](#-contributing)

---

**Version 3.0.1** — Major update of the fuzzy aggregation engine, with historical operator preservation, improved and triangulated functions, analytical monotonicity validation, the Aggregation Laboratory, and expanded translations.

---

## Description

**FR :**  
FuzzyAttributes est un plugin QGIS qui permet de convertir des **attributs ou rasters** en **valeurs floues** (degrés d’appartenance entre 0 et 1) à l’aide de fonctions d’appartenance classiques : linéaire croissante/décroissante, triangulaire, trapézoïdale, sigmoïde S et Z, gaussienne.
La version 3.0 conserve les fonctions historiques d’agrégation et enrichit le module avec six fonctions particulières améliorées, 44 variantes triangulées par interpolation de Delaunay, un générateur de fonctions asymétriques et une validation analytique de la monotonie. Elle ajoute également un laboratoire de comparaison et de visualisation des agrégateurs.
Nouveaux modules raster :
- 🔹 **Fuzzy Raster** : transformation floue d’un raster numérique monobande.  
- 🔸 **Raster Aggregation** : agrégation floue de deux rasters avec fonctions paramétrables.  
- 🔶 **Classes → Fuzzy Raster** : reclassification d’un raster catégoriel depuis un CSV (mapping classe→valeur floue).

**Mode d’emploi complet** : [Guide utilisateur FuzzyAttributes](https://www.sigterritoires.fr/index.php/fuzzyattributes/)

---
**EN :**  

FuzzyAttributes is a QGIS plugin that converts **attributes or rasters** into **fuzzy values** (membership degrees between 0 and 1) using classic membership functions: linear increasing/decreasing, triangular, trapezoidal, sigmoid S and Z, Gaussian.
Version 3.0 preserves the historical aggregation operators and extends the module with six dedicated improved functions, 44 Delaunay-triangulated variants, an asymmetric-function generator and analytical monotonicity validation. It also introduces an aggregation laboratory for comparing and visualizing operators.
New raster modules:
- 🔹 **Fuzzy Raster**: fuzzy transformation of a single-band digital raster.
- 🔸 **Raster Aggregation**: fuzzy aggregation of two rasters with configurable functions.  
- 🔶 **Classes → Fuzzy Raster**: reclassification of a categorical raster from a CSV (class→fuzzy value mapping).

**Complete user guide**: [FuzzyAttributes User Guide](https://www.sigterritoires.fr/index.php/en/fuzzyattributesen/)

---
** ES **

FuzzyAttributes 3.0 es un complemento de QGIS que permite convertir **atributos o rásteres** en **valores difusos** (grados de pertenencia entre 0 y 1) utilizando funciones de pertenencia clásicas: lineal creciente/decreciente, triangular, trapezoidal, sigmoide S y Z, gaussiana. La versión 3.0 conserva las funciones históricas de agregación e incorpora seis funciones particulares mejoradas, 44 variantes trianguladas mediante interpolación de Delaunay, un generador de funciones asimétricas y una validación analítica de la monotonía. También incorpora un laboratorio para comparar y visualizar los agregadores.

Nuevos módulos ráster:
- 🔹 **Fuzzy Raster**: transformación difusa de un ráster digital monobanda.
- 🔸 **Raster Aggregation**: agregación difusa de dos rásteres con funciones configurables.  
- 🔶 **Classes → Fuzzy Raster**: reclasificación de un ráster categórico a partir de un CSV (mapeo clase→valor difuso).

**Instrucciones completas**: [Guía del usuario de FuzzyAttributes](https://www.sigterritoires.fr/index.php/es/fuzzyattributeses/)

---
** PT **

O FuzzyAttributes 3.0 é um plugin do QGIS que permite converter atributos ou rasters em valores difusos (graus de pertencimento entre 0 e 1) utilizando funções de pertencimento clássicas: linear crescente/decrescente, triangular, trapezoidal, sigmoide S e Z, gaussiana. A versão 3.0 mantém as funções históricas de agregação e acrescenta seis funções especiais melhoradas, 44 variantes trianguladas por interpolação de Delaunay, um gerador de funções assimétricas e validação analítica da monotonicidade. Inclui também um laboratório para comparar e visualizar os agregadores.
Novos módulos raster:
- 🔹 **Fuzzy Raster**: transformação difusa de um raster digital monobanda.
- 🔸 **Raster Aggregation**: agregação difusa de dois rasters com funções configuráveis.  
- 🔶 **Classes → Fuzzy Raster**: reclassificação de um raster categórico a partir de um CSV (mapeamento classe→valor difuso).

**Manual de instruções completo**: [Guia do usuário FuzzyAttributes](https://www.sigterritoires.fr/index.php/pt/fuzzyattributespt/)

## 🧩 Features

### Vector
- Fuzzification of numeric fields using linear, triangular, trapezoidal, sigmoid (S/Z) and Gaussian membership functions.
- Text-to-fuzzy mapping.
- Fuzzy aggregation of criteria.
- Historical aggregation operators retained for compatibility.
- Six enhanced operators, identified by the `_new` suffix.
- Asymmetric aggregation-function generation, including five-digit codes and compatibility with historical four-digit codes.
- Delaunay-triangulated variants using barycentric interpolation.
- Analytical checks of monotonicity and operator properties.

### Aggregation laboratory

The independent aggregation laboratory is designed for advanced users, researchers and anyone interested in exploring, understanding and comparing fuzzy aggregation operators.

It provides:

- **Four operator families:**
  - Historical (Legacy): original aggregation functions.
  - Enhanced: six improved functions identified by the `_new` suffix.
  - Triangulated: 44 variants based on Delaunay triangulation and barycentric interpolation.
  - Asymmetric: operators generated from five-digit reference codes.
- Function descriptions, mathematical expressions and reference-point information.
- Interactive testing of aggregation functions using input values A and B.
- Mathematical property checks, including bounds [0,1], symmetry, monotonicity and numerical continuity.
- Interactive 2D maps and 3D surfaces for visualizing operator behaviour.
- Comparison of two operators, including side-by-side 3D surfaces, an absolute-difference map and statistical indicators:
  - Maximum absolute difference.
  - Mean absolute difference.
  - RMSE (Root Mean Square Error).
- Explanatory help adapted to the selected operator family.
- Detailed explanations of the three-digit laboratory codes.
- Support for five-digit asymmetric operator codes, with explanations displayed before code entry.
- Symmetry is treated as a diagnostic property rather than a validity requirement for asymmetric operators.

The laboratory is independent of the regular aggregation workflow. It provides an experimental environment for analysing operators without modifying the plugin's standard aggregation engine.

### Raster
- Fuzzy transformation of single-band rasters.
- Fuzzy aggregation of two rasters.
- Reclassification of categorical rasters from a CSV class-to-fuzzy-value mapping.
- Raster aggregation retains its dedicated five-question preference dialog and five-digit operator coding.
- Raster aggregation uses the harmonized function families: historical, enhanced, triangulated and asymmetric operators.
- Existing raster processing for extent, dimensions, alignment and resampling is retained.

### General
- Automatic `.fzy` metadata files for generated rasters.
- Output symbology options (graduated symbols or color ramp).
- Multilingual interface and translations: French, English, Spanish and Portuguese.

---

## ⚙️ Installation

1. Clone or download:
```bash
git clone https://github.com/SigEtTerritoires/FuzzyAttributes.git
```

2. Copy the plugin folder to your QGIS plugin directory:
- **Windows:** `%APPDATA%/QGIS/QGIS3/profiles/default/python/plugins/`  
- **Linux/macOS:** `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/`

3. Restart QGIS and enable *FuzzyAttributes* in **Plugins → Manage and Install Plugins**.

---

## 🖱️ Usage Overview

### 1️⃣ Fuzzy Transformation (Vector)
Menu: `FuzzyAttributes > Transformation floue`  
Sélection d’une couche vectorielle et d’un champ numérique → régler la fonction → appliquer.
![Fuzzy transformation dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/attributs.jpg)


### 2️⃣ Text → Fuzzy Mapping
Menu: `FuzzyAttributes > Texte vers flou`  
Charger valeurs uniques d’un champ texte, définir mapping `texte → [0..1]`, créer attribut flou.
![Fuzzy text mapping dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/text_fuzzy.jpg)


### 3️⃣ Vector Aggregation
Menu: `FuzzyAttributes > Agrégation floue`  
Choisir deux critères, définir la fonction d’agrégation, lancer l’agrégation.
![Fuzzy aggregation dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/aggregation.jpg)

Définition de la fonction d'agrégation

![Fuzzy aggregation function dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/fzyaggr_fonction.jpg)

* Sélectionnez un style pour la couche de sortie : dégradé ou  rampe de couleurs.
* Sélectionnez pour appliquer ou non comme style par défaut  pour la base de données
* La couche résultante s'affiche avec une symbologie dégradée basée sur l'attribut d'agrégation.

![Fuzzy aggregation layer](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/resultat.jpg)

### 4️⃣ Raster Fuzzification (New)
Menu: `FuzzyRaster`  
Sélection d’un raster monobande → appliquer une fonction floue → créer un raster `fzy_<nom>.tif`.

![Raster -> fuzzy dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/raster_fuzzy.jpg)

### 5️⃣ Raster Aggregation (New)
Menu: `Raster Aggregation`  
Sélection de deux rasters → choisir CRS cible / résolution / étendue / méthode de rééchantillonnage → définir la fonction d’agrégation → produire raster de sortie.

![Raster aggregation dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/raster_aggregation.jpg)

### 6️⃣ Classes → Fuzzy (New)
Menu: `Classes vers flou`  
Charger mapping CSV `classe;fuzzy` → reclasser raster catégoriel → produire raster flou.

![Classes -> Fuzzy dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/class_fuzzy.jpg)

### 7️⃣ Aggregation Laboratory (New in 3.0)
Menu: `Laboratoire des agrégateurs`  
Explore and compare aggregation operators from the three available families: historical operators, the six dedicated improved functions, and Delaunay-triangulated variants. The laboratory provides 2D and 3D visualizations, difference maps, numerical indicators, and diagnostics for symmetry and monotonicity.

Generated asymmetric functions use a five-digit code format; legacy four-digit codes remain supported. Analytical monotonicity validation rejects non-monotone functions before they can be used to create an aggregated output layer.

![Classes -> Fuzzy dialog](https://raw.githubusercontent.com/SigEtTerritoires/FuzzyAttributes/main/resources/images/laboratoire_agregateurs.jpg)
---

## 🧮 About Fuzzy Aggregation Functions

Le module Fuzzy Aggregation conserve les fonctions historiques afin de préserver la compatibilité des projets existants. La version 3.0 ajoute six fonctions particulières améliorées et 44 variantes triangulées construites à partir d’une triangulation de Delaunay. Le générateur prend en charge les nouveaux codes asymétriques à cinq chiffres tout en conservant la compatibilité avec les anciens codes à quatre chiffres. Les fonctions générées sont soumises à une validation analytique de monotonie ; les fonctions non monotones sont refusées avant l’agrégation. Le Laboratoire des agrégateurs permet de comparer les familles de fonctions, leurs surfaces 2D/3D et leurs différences.

---

## 📂 File Outputs

- Fichiers GeoTIFF (`.tif`) pour rasters de sortie.
- Fichiers métadonnées `.fzy` (format CSV/text) accompagnant les rasters générés.
- Si le fichier de sortie existe : dialogue pour écraser ou renommer automatiquement (`_1`, `_2`, ...).

---

## 🈳 Translations

Les sources de traduction (`.ts`) et les fichiers compilés (`.qm`) sont dans le dossier `i18n/`.

Mise à jour des fichiers `.ts` avec Qt Linguist (`lupdate`) :
```bat
lupdate . -recursive -extensions py,ui -ts i18n/FuzzyAttributes_fr.ts i18n/FuzzyAttributes_en.ts i18n/FuzzyAttributes_es.ts i18n/FuzzyAttributes_pt.ts
```
Cette commande parcourt récursivement les fichiers Python et Qt Designer du plugin. Vérifiez que tous les fichiers contenant des chaînes traduisibles sont inclus dans le répertoire parcouru.

Compiler les `.ts` en `.qm` :
```bash
lrelease i18n/FuzzyAttributes_fr.ts -qm i18n/FuzzyAttributes_fr.qm
# répéter pour les autres langues
```

---

## 🧑‍💻 Development Notes

### UI → Python (Qt6)
```bash
pyuic6 -o ui_fuzzyattributes_dialog.py fuzzyattributes_dialog.ui
pyuic6 -o ui_fuzzytext_dialog.py fuzzytext_dialog.ui
pyuic6 -o ui_aggregation_function_dialog.py aggregation_function_dialog.ui
```

### Bonnes pratiques internes
- Centraliser fonctions d’agrégation dans `fuzzy_functions.py`.
- Mettre la gestion raster (reprojection / alignement / lecture-écriture) dans `raster_processing.py`.
- Tester les reprojections avant calcul d’emprise commune (convertir extent de chaque raster dans le CRS cible).

---

## 🪪 License

Ce plugin est sous **GNU GPL v3.0** — voir le fichier `LICENSE`.

---

## 🤝 Contributing

Signaler issues / PRs :  
https://github.com/SigEtTerritoires/FuzzyAttributes/issues
