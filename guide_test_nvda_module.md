# Guide de test du module NVDA Manus Assistant enrichi

## Prérequis pour les tests

Avant de commencer les tests, assurez-vous que les conditions suivantes sont remplies :

**Configuration système** : NVDA 2019.3 ou plus récent doit être installé sur un système Windows. Une clé API Manus valide est nécessaire pour tester les fonctionnalités d'interaction avec l'IA.

**Installation du module** : Le fichier `ManusAssistantEnhanced_v2.nvda-addon` doit être installé via le gestionnaire de modules complémentaires NVDA. Après l'installation, NVDA doit être redémarré pour que le module soit actif.

**Accès à l'interface Manus** : Pour tester la reconnaissance d'interface, vous devez avoir accès au site web Manus (manus.im) ou à l'application desktop Manus si elle est disponible.

## Tests des fonctionnalités de base

### Test 1 : Vérification de l'installation

**Objectif** : Confirmer que le module est correctement installé et chargé.

**Procédure** : Après le redémarrage de NVDA, appuyez sur `NVDA+M`. Vous devriez entendre le message "Bonjour de Manus AI enrichi avec reconnaissance d'interface!". Si ce message n'apparaît pas, vérifiez l'installation du module dans le gestionnaire de modules complémentaires.

### Test 2 : Configuration de la clé API

**Objectif** : Vérifier que l'interface de configuration fonctionne correctement.

**Procédure** : Appuyez sur `NVDA+Control+M` pour ouvrir la boîte de dialogue de configuration. Naviguez dans les différentes sections (Réponses automatiques, Reconnaissance d'interface) et saisissez votre clé API Manus. Validez avec "OK" et vérifiez que les paramètres sont sauvegardés.

### Test 3 : Synthèse vocale

**Objectif** : Tester la fonctionnalité de synthèse vocale de Manus AI.

**Procédure** : Sélectionnez un texte dans n'importe quelle application (par exemple, dans le Bloc-notes). Appuyez sur `NVDA+Shift+S`. Le module devrait annoncer "Demande de synthèse vocale à Manus AI..." suivi de la lecture audio du texte sélectionné via les voix Manus.

## Tests des réponses automatiques

### Test 4 : Détection de contexte

**Objectif** : Vérifier que le module détecte automatiquement les contextes appropriés.

**Procédure** : Ouvrez un document contenant un long texte (plus de 500 mots). Le module devrait détecter automatiquement qu'un résumé pourrait être utile et proposer cette action. Vérifiez avec `NVDA+Control+Alt+L` pour lister les actions en attente.

### Test 5 : Exécution des réponses automatiques

**Objectif** : Tester l'exécution des différents types de réponses automatiques.

**Procédure** : Pour chaque type de réponse automatique, créez le contexte approprié (texte long pour résumé, texte en langue étrangère pour traduction, etc.) et testez les raccourcis correspondants (`NVDA+Alt+R`, `NVDA+Alt+T`, etc.).

## Tests de reconnaissance d'interface

### Test 6 : Détection de l'interface Manus

**Objectif** : Vérifier que le module détecte correctement l'interface web de Manus.

**Procédure** : Ouvrez votre navigateur web et naviguez vers le site Manus (manus.im). Une fois sur le site, appuyez sur `NVDA+Control+I` pour vérifier le statut de l'interface. Le module devrait annoncer "Interface Manus active (contexte: web)" avec le nombre d'éléments détectés.

### Test 7 : Navigation dans l'interface

**Objectif** : Tester la navigation entre les éléments de l'interface Manus.

**Procédure** : Sur le site Manus, utilisez `NVDA+Control+RightArrow` et `NVDA+Control+LeftArrow` pour naviguer entre les éléments détectés. Le module devrait annoncer le nom et le type de chaque élément (bouton, champ de texte, etc.).

### Test 8 : Interaction directe avec les éléments

**Objectif** : Vérifier que les interactions directes avec l'interface fonctionnent.

**Procédure** : Testez les raccourcis suivants sur l'interface Manus :
- `NVDA+Control+1` : Aller au champ de saisie
- `NVDA+Control+N` : Nouvelle conversation
- `NVDA+Control+Shift+S` : Ouvrir les paramètres Manus

### Test 9 : Envoi rapide de message

**Objectif** : Tester la fonctionnalité d'envoi rapide de message.

**Procédure** : Sélectionnez du texte dans n'importe quelle application, puis appuyez sur `NVDA+Shift+Enter`. Le module devrait automatiquement naviguer vers l'interface Manus, saisir le texte dans le champ approprié, et l'envoyer.

## Tests de robustesse

### Test 10 : Gestion des erreurs

**Objectif** : Vérifier que le module gère correctement les situations d'erreur.

**Procédure** : Testez les scénarios suivants :
- Utilisation des fonctionnalités sans clé API configurée
- Tentative d'interaction avec l'interface Manus quand elle n'est pas disponible
- Utilisation des raccourcis dans des contextes inappropriés

Le module devrait annoncer des messages d'erreur clairs et informatifs dans chaque cas.

### Test 11 : Performance et stabilité

**Objectif** : Vérifier que le module n'affecte pas négativement les performances de NVDA.

**Procédure** : Utilisez NVDA normalement pendant une session prolongée (au moins 30 minutes) avec le module activé. Vérifiez qu'il n'y a pas de ralentissements, de blocages, ou de messages d'erreur inattendus.

### Test 12 : Activation/Désactivation des fonctionnalités

**Objectif** : Tester les commandes de gestion des fonctionnalités.

**Procédure** : Utilisez les raccourcis suivants et vérifiez leur effet :
- `NVDA+Control+Alt+A` : Activer/Désactiver les réponses automatiques
- `NVDA+Control+Alt+U` : Activer/Désactiver la reconnaissance d'interface
- `NVDA+Control+Alt+C` : Effacer les actions en attente

## Critères de validation

Pour qu'un test soit considéré comme réussi, les critères suivants doivent être respectés :

**Fonctionnalité** : La fonctionnalité testée doit s'exécuter comme attendu sans erreur critique.

**Accessibilité** : Toutes les interactions doivent être annoncées clairement par NVDA avec des messages informatifs et compréhensibles.

**Performance** : Les fonctionnalités ne doivent pas causer de ralentissements perceptibles de NVDA ou du système.

**Robustesse** : Les situations d'erreur doivent être gérées gracieusement avec des messages d'erreur appropriés.

## Résolution des problèmes courants

**Le module ne se charge pas** : Vérifiez que NVDA a été redémarré après l'installation et que le fichier `.nvda-addon` n'est pas corrompu.

**La reconnaissance d'interface ne fonctionne pas** : Assurez-vous d'être sur le bon site web (manus.im) et que la fonctionnalité est activée dans la configuration.

**Les réponses automatiques ne se déclenchent pas** : Vérifiez que la fonctionnalité est activée et que vous êtes dans un contexte approprié (texte suffisamment long, etc.).

**Erreurs de clé API** : Vérifiez que votre clé API Manus est correcte et active, et qu'elle est bien saisie dans la configuration du module.

Ce guide de test permet de valider de manière systématique toutes les fonctionnalités du module NVDA Manus Assistant enrichi et d'identifier rapidement les problèmes potentiels.
