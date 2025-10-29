_# Module complémentaire Manus Assistant (Enrichi) pour NVDA

Ce module complémentaire, dans sa version enrichie, intègre des fonctionnalités de **réponses automatiques intelligentes** et de **reconnaissance d'interface** pour une interaction proactive avec l'assistant IA Manus directement depuis NVDA.

## 1. Fonctionnalités principales

### 1.1. Fonctionnalités de base

*   **Synthèse vocale de Manus AI** : Lisez le texte sélectionné avec les voix de haute qualité de Manus AI (`NVDA+Shift+S`).
*   **Assistance IA générale** : Obtenez des résumés, des explications et d'autres formes d'assistance pour le texte sélectionné (`NVDA+Shift+A`).
*   **Configuration facile** : Configurez votre clé API Manus via une boîte de dialogue simple (`NVDA+Control+M`).

### 1.2. Réponses automatiques intelligentes

Le module analyse désormais votre contexte de manière proactive pour vous proposer des actions pertinentes. Lorsqu'une action est disponible, une notification sonore et/ou vocale vous l'indique. Vous pouvez alors utiliser les raccourcis ci-dessous pour exécuter l'action proposée.

*   **Résumé automatique de documents** (`NVDA+Alt+R`)
*   **Traduction automatique** (`NVDA+Alt+T`)
*   **Définition automatique de mots** (`NVDA+Alt+D`)
*   **Explication automatique d'erreurs** (`NVDA+Alt+E`)
*   **Analyse automatique de liens** (`NVDA+Alt+U`)

### 1.3. NOUVEAU : Reconnaissance et interaction avec l'interface Manus

Le module peut maintenant **détecter automatiquement l'interface web de Manus** et vous permettre d'interagir avec elle de manière fluide et accessible.

*   **Détection automatique** : Le module sait quand vous êtes sur le site de Manus.
*   **Navigation simplifiée** : Naviguez entre les éléments de l'interface Manus avec `NVDA+Control+Flèches`.
*   **Actions directes** : Utilisez des raccourcis pour envoyer des messages, démarrer une nouvelle conversation, etc.

## 2. Raccourcis clavier

| Action | Raccourci |
| --- | --- |
| **Interaction de base** | |
| Dire bonjour | `NVDA+M` |
| Ouvrir la configuration | `NVDA+Control+M` |
| Synthèse vocale du texte sélectionné | `NVDA+Shift+S` |
| Assistance IA pour le texte sélectionné | `NVDA+Shift+A` |
| **Réponses automatiques** | |
| Exécuter le résumé automatique | `NVDA+Alt+R` |
| Exécuter la traduction automatique | `NVDA+Alt+T` |
| Exécuter les définitions automatiques | `NVDA+Alt+D` |
| Exécuter l'explication d'erreur | `NVDA+Alt+E` |
| Exécuter l'analyse de liens | `NVDA+Alt+U` |
| **Gestion des réponses automatiques** | |
| Activer/Désactiver les réponses automatiques | `NVDA+Control+Alt+A` |
| Lister les actions en attente | `NVDA+Control+Alt+L` |
| Effacer les actions en attente | `NVDA+Control+Alt+C` |
| **Interaction avec l'interface Manus** | |
| Envoyer le texte sélectionné à Manus | `NVDA+Shift+Enter` |
| Démarrer une nouvelle conversation | `NVDA+Control+N` |
| Ouvrir les paramètres Manus | `NVDA+Control+Shift+S` |
| Ouvrir l'historique Manus | `NVDA+Control+H` |
| Déclencher l'upload de fichier | `NVDA+Control+U` |
| **Navigation dans l'interface Manus** | |
| Élément suivant | `NVDA+Control+RightArrow` |
| Élément précédent | `NVDA+Control+LeftArrow` |
| Activer l'élément sélectionné | `NVDA+Control+Space` |
| Aller au champ de saisie | `NVDA+Control+1` |
| Aller au bouton d'envoi | `NVDA+Control+2` |
| **Informations et gestion** | |
| Statut de l'interface Manus | `NVDA+Control+I` |
| Lister les éléments détectés | `NVDA+Control+Shift+L` |
| Activer/Désactiver la reconnaissance d'interface | `NVDA+Control+Alt+U` |

## 3. Installation

1.  **Important** : Si vous aviez une version précédente, désinstallez-la d'abord via le gestionnaire de modules complémentaires.
2.  Téléchargez le fichier `ManusAssistantEnhanced.nvda-addon`.
3.  Ouvrez le gestionnaire de modules complémentaires de NVDA (Menu NVDA > Outils > Gérer les modules complémentaires).
4.  Cliquez sur "Installer" et sélectionnez le fichier `.nvda-addon`.
5.  Redémarrez NVDA lorsque vous y êtes invité.

## 4. Configuration

1.  Après l'installation, appuyez sur `NVDA+Control+M` pour ouvrir la boîte de dialogue de configuration.
2.  Entrez votre clé API Manus.
3.  Explorez les onglets "Réponses automatiques" et "Reconnaissance d'interface" pour personnaliser les fonctionnalités.

## 5. Notes de développement

*   La reconnaissance d'interface est optimisée pour l'interface web de Manus. Elle peut ne pas fonctionner sur d'autres sites.
*   Le module utilise des heuristiques pour identifier les éléments. Des mises à jour de l'interface Manus pourraient nécessiter une mise à jour du module.
*   Cette version est une avancée significative et nous sommes ouverts à vos retours pour l'améliorer.
_
