# Module complémentaire NVDA Manus Assistant (Enrichi)

[![NVDA](https://img.shields.io/badge/NVDA-2019.3%2B-blue)](https://www.nvaccess.org/)
[![Python](https://img.shields.io/badge/Python-3.7%2B-green)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Un module complémentaire NVDA avancé qui intègre des **réponses automatiques intelligentes** et une **reconnaissance d'interface complète** pour une interaction fluide avec l'assistant IA Manus.

## 🚀 Fonctionnalités principales

### ✨ Réponses automatiques intelligentes
- **Détection contextuelle** : Analyse automatique du contenu pour proposer des actions pertinentes
- **Résumé automatique** : Détecte les longs documents et propose un résumé
- **Traduction intelligente** : Identifie les langues étrangères et propose une traduction
- **Définitions contextuelles** : Détecte les acronymes et termes complexes
- **Explication d'erreurs** : Analyse les messages d'erreur et propose des solutions
- **Analyse de liens** : Résume le contenu probable des URLs

### 🎯 Reconnaissance d'interface Manus
- **Détection automatique** : Reconnaît automatiquement l'interface web de Manus
- **Navigation intelligente** : Navigation fluide entre tous les éléments de l'interface
- **Interaction directe** : Raccourcis dédiés pour toutes les actions courantes
- **Statut en temps réel** : Informations détaillées sur l'état de l'interface
- **Moteur de règles** : Système robuste d'identification des éléments UI

### 🔊 Synthèse vocale avancée
- **Voix Manus AI** : Utilise les voix de haute qualité de Manus
- **Lecture audio** : Lecture automatique des réponses de l'IA
- **Support multilingue** : Compatible avec différentes langues

## 📦 Installation

### Prérequis
- **NVDA 2019.3 ou plus récent**
- **Windows 7/8/10/11**
- **Clé API Manus** (obtenue sur [manus.im](https://manus.im))

### Installation du module
1. Téléchargez le fichier `ManusAssistantEnhanced_v2.nvda-addon`
2. Ouvrez le gestionnaire de modules complémentaires NVDA
3. Cliquez sur "Installer" et sélectionnez le fichier téléchargé
4. Redémarrez NVDA
5. Configurez votre clé API avec `NVDA+Control+M`

## 🎮 Guide d'utilisation

### Raccourcis essentiels

| Fonction | Raccourci |
|----------|-----------|
| **Configuration** | `NVDA+Control+M` |
| **Synthèse vocale** | `NVDA+Shift+S` |
| **Assistance IA** | `NVDA+Shift+A` |
| **Envoi rapide à Manus** | `NVDA+Shift+Enter` |
| **Nouvelle conversation** | `NVDA+Control+N` |
| **Navigation Manus** | `NVDA+Control+Flèches` |
| **Statut interface** | `NVDA+Control+I` |

### Réponses automatiques

| Action | Raccourci |
|--------|-----------|
| Résumé automatique | `NVDA+Alt+R` |
| Traduction automatique | `NVDA+Alt+T` |
| Définitions | `NVDA+Alt+D` |
| Explication d'erreurs | `NVDA+Alt+E` |
| Analyse de liens | `NVDA+Alt+U` |

Consultez la [documentation complète](doc/readme.md) pour tous les raccourcis et fonctionnalités.

## 🏗️ Architecture technique

Le module est organisé en composants modulaires :

```
globalPlugins/
├── ManusAssistant.py      # Plugin principal et gestion des raccourcis
├── manus_api_client.py    # Client API Manus
├── context_detector.py    # Détection de contexte automatique
├── action_manager.py      # Gestion des réponses automatiques
├── ui_detector.py         # Détection d'éléments d'interface
└── ui_interaction.py      # Interaction avec l'interface Manus

gui/
└── settingsDialogs.py     # Interface de configuration

doc/
└── readme.md              # Documentation utilisateur
```

## 🧪 Tests et validation

Le projet inclut un [guide de test complet](guide_test_nvda_module.md) couvrant :
- Tests des fonctionnalités de base
- Validation des réponses automatiques
- Tests de reconnaissance d'interface
- Tests de robustesse et performance

## 📚 Documentation

- **[Guide utilisateur](doc/readme.md)** - Documentation complète pour les utilisateurs
- **[Guide de test](guide_test_nvda_module.md)** - Procédures de validation
- **[Analyse d'interface](interface_analysis.md)** - Spécifications techniques
- **[Conception UI](ui_detection_design.md)** - Architecture du système de détection
- **[Suggestions d'améliorations](ameliorations_suggestions.md)** - Roadmap future

## 🔧 Développement

### Structure du projet
```bash
# Cloner le projet
git clone https://github.com/[username]/nvda-manus-assistant.git

# Structure des fichiers
nvda-manus-assistant/
├── globalPlugins/          # Code source du module
├── gui/                    # Interface utilisateur
├── doc/                    # Documentation
├── manifest.ini            # Métadonnées du module
└── *.nvda-addon           # Package d'installation
```

### Contribution
Les contributions sont les bienvenues ! Veuillez :
1. Fork le projet
2. Créer une branche pour votre fonctionnalité
3. Committer vos changements
4. Pousser vers la branche
5. Ouvrir une Pull Request

## 🐛 Support et bugs

Pour signaler un bug ou demander une fonctionnalité :
1. Vérifiez les [issues existantes](../../issues)
2. Créez une nouvelle issue avec :
   - Description détaillée du problème
   - Version de NVDA utilisée
   - Étapes pour reproduire le bug
   - Logs d'erreur si disponibles

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 🙏 Remerciements

- **Équipe NVDA** pour le framework de développement de modules
- **Équipe Manus** pour l'API et les services IA
- **Communauté des utilisateurs** pour les retours et suggestions

## 🔗 Liens utiles

- [Site officiel NVDA](https://www.nvaccess.org/)
- [Manus AI](https://manus.im)
- [Documentation NVDA pour développeurs](https://www.nvaccess.org/files/nvda/documentation/developerGuide.html)

---

**Développé avec ❤️ pour améliorer l'accessibilité numérique**
