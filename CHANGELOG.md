# Changelog

Toutes les modifications notables de ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [2.0.0] - 2024-10-29

### Ajouté
- **Reconnaissance d'interface Manus complète**
  - Détection automatique de l'interface web de Manus
  - Navigation intelligente entre tous les éléments UI
  - Interaction directe avec boutons, champs de saisie, menus
  - Moteur de règles sophistiqué pour l'identification d'éléments
  
- **Nouveaux raccourcis d'interaction**
  - `NVDA+Shift+Enter` : Envoi rapide du texte sélectionné
  - `NVDA+Control+N` : Nouvelle conversation Manus
  - `NVDA+Control+Flèches` : Navigation entre éléments Manus
  - `NVDA+Control+1/2` : Accès direct aux éléments principaux
  
- **Statut et informations en temps réel**
  - `NVDA+Control+I` : Statut de l'interface Manus
  - `NVDA+Control+Shift+L` : Liste des éléments détectés
  - `NVDA+Control+Alt+U` : Activation/désactivation de la reconnaissance
  
- **Configuration avancée**
  - Nouvelle section "Reconnaissance d'interface" dans les paramètres
  - Options de personnalisation de la détection UI
  - Informations sur les raccourcis dans l'interface de configuration

### Amélioré
- Architecture modulaire avec séparation des responsabilités
- Performance optimisée de la détection d'interface
- Messages d'erreur plus informatifs
- Documentation enrichie avec guides de test

### Technique
- Nouveau module `ui_detector.py` pour la détection d'éléments
- Nouveau module `ui_interaction.py` pour l'interaction avec l'interface
- Classes `ManusUIModel` et `ManusUIElement` pour la modélisation
- Gestionnaire `ManusUINavigator` pour la navigation

## [1.0.0] - 2024-10-29

### Ajouté
- **Fonctionnalités de base**
  - Synthèse vocale avec les voix Manus AI
  - Assistance IA pour le texte sélectionné
  - Configuration via interface NVDA
  
- **Réponses automatiques intelligentes**
  - Résumé automatique de documents longs
  - Traduction automatique de langues étrangères
  - Définition automatique de mots complexes
  - Explication automatique d'erreurs système
  - Analyse automatique de liens (URLs)
  
- **Système de détection contextuelle**
  - Détection de longueur de texte pour résumés
  - Détection de langues étrangères
  - Identification d'acronymes et termes techniques
  - Reconnaissance de messages d'erreur
  - Détection d'URLs dans le contenu
  
- **Gestion des actions automatiques**
  - File d'attente des actions proposées
  - Raccourcis dédiés pour chaque type d'action
  - Activation/désactivation globale des réponses automatiques
  
- **Interface de configuration complète**
  - Configuration de la clé API Manus
  - Personnalisation des types de réponses automatiques
  - Paramètres avancés (seuils, préférences)
  - Activation/désactivation de la lecture audio

### Raccourcis clavier
- `NVDA+M` : Test de fonctionnement
- `NVDA+Control+M` : Configuration
- `NVDA+Shift+S` : Synthèse vocale du texte sélectionné
- `NVDA+Shift+A` : Assistance IA
- `NVDA+Alt+R/T/D/E/U` : Exécution des réponses automatiques
- `NVDA+Control+Alt+A/C/L` : Gestion des réponses automatiques

### Technique
- Architecture modulaire avec composants séparés
- Client API Manus avec gestion d'erreurs
- Système de configuration intégré à NVDA
- Support de la lecture audio via `winsound`
- Threading pour les opérations asynchrones
