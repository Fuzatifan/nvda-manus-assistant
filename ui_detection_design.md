
# Conception du système de détection d'éléments UI

## 1. Introduction

Ce document décrit l'architecture du système de détection d'éléments d'interface utilisateur (UI) pour le module NVDA Manus. L'objectif est de créer un système robuste capable d'identifier les éléments de l'interface Manus, qu'elle soit web ou desktop, et de fournir des informations structurées pour l'interaction.

## 2. Architecture générale

Le système de détection d'éléments UI sera composé de trois couches principales :

1.  **Couche de capture (Capture Layer)** : Responsable de la collecte des informations brutes sur l'interface utilisateur depuis NVDA.
2.  **Couche de traitement (Processing Layer)** : Analyse les informations brutes pour identifier les éléments pertinents de l'interface Manus.
3.  **Couche de modélisation (Modeling Layer)** : Crée un modèle de données structuré de l'interface Manus, qui sera utilisé par le reste du module.

## 3. Couche de capture

Cette couche utilisera les APIs de NVDA pour capturer les informations sur les objets de l'interface.

*   **`appModules`** : Des modules spécifiques seront créés pour les navigateurs web (Chrome, Firefox, Edge) et pour l'application desktop Manus (si elle existe). Ces modules permettront de gérer les spécificités de chaque application.
*   **`globalPlugins`** : Le plugin global continuera de surveiller les événements système pour détecter l'apparition de nouvelles fenêtres ou le changement de focus.
*   **`treeInterceptor`** : Pour les applications web, un `treeInterceptor` sera utilisé pour accéder au DOM de la page et en extraire les informations.
*   **`UIA` (UI Automation)** : Pour les applications desktop, l'API UIA de Windows sera utilisée pour inspecter l'arborescence des éléments de l'interface.

## 4. Couche de traitement

Cette couche est le cœur du système de détection. Elle analysera les données brutes pour identifier les éléments de l'interface Manus.

*   **Moteur de règles (Rules Engine)** : Un ensemble de règles sera défini pour identifier les éléments Manus. Ces règles seront basées sur :
    *   **Les propriétés des éléments** : `name`, `role`, `description`, `class`, `id`, `aria-label`, etc.
    *   **La structure de l'interface** : La position relative des éléments, leur hiérarchie.
    *   **Le contenu textuel** : La présence de mots-clés spécifiques à Manus.
*   **Classification des éléments** : Chaque élément identifié sera classifié selon son type (bouton, champ de texte, menu, etc.) et sa fonction (envoyer, annuler, etc.).
*   **Extraction de métadonnées** : Des informations supplémentaires seront extraites pour chaque élément, comme l'état (activé, désactivé), la valeur, etc.

## 5. Couche de modélisation

Cette couche créera un modèle de données unifié de l'interface Manus, indépendamment de la technologie sous-jacente (web ou desktop).

*   **`ManusUIModel`** : Une classe Python représentera l'état actuel de l'interface Manus. Elle contiendra une liste d'objets `ManusUIElement`.
*   **`ManusUIElement`** : Une classe représentant un élément de l'interface, avec ses propriétés (type, fonction, état, etc.) et les actions possibles (cliquer, saisir du texte, etc.).
*   **Mise à jour du modèle** : Le modèle sera mis à jour en temps réel en réponse aux événements de l'interface.

## 6. Exemple de flux de travail

1.  L'utilisateur ouvre l'application Manus.
2.  Le `globalPlugin` détecte la nouvelle fenêtre et active le `appModule` correspondant.
3.  Le `appModule` utilise un `treeInterceptor` (pour le web) ou `UIA` (pour le desktop) pour capturer l'arborescence des éléments de l'interface.
4.  Les données brutes sont envoyées au moteur de règles de la couche de traitement.
5.  Le moteur de règles identifie les éléments Manus et les classifie.
6.  La couche de modélisation crée et met à jour le `ManusUIModel`.
7.  Le reste du module NVDA peut maintenant utiliser le `ManusUIModel` pour interagir avec l'interface de manière structurée et accessible.

## 7. Prochaines étapes

1.  **Développer les `appModules`** pour les navigateurs cibles.
2.  **Implémenter le moteur de règles** avec un premier ensemble de règles pour les éléments de base de l'interface Manus.
3.  **Créer les classes `ManusUIModel` et `ManusUIElement`**.
4.  **Intégrer le système de détection** avec le reste du module NVDA.
