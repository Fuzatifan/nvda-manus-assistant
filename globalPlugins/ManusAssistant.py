import globalPluginHandler
import scriptHandler
import ui
import api
import config
import threading
import os
from . import manus_api_client
from . import context_detector
from . import action_manager
from . import ui_detector
from . import ui_interaction

def _(text):
    return text

class ManusAssistantConfig(config.ConfigSection):
    def _define_specs(self):
        self.spec("apiKey", "", _("Clé API Manus"))
        # Réponses automatiques
        self.spec("autoResponsesEnabled", True, _("Activer les réponses automatiques"))
        self.spec("audioResponses", True, _("Lecture audio des réponses"))
        # Types de réponses automatiques
        self.spec("resumeDocumentEnabled", True, _("Résumé automatique de documents"))
        self.spec("translateTextEnabled", True, _("Traduction automatique"))
        self.spec("defineWordsEnabled", True, _("Définition automatique de mots"))
        self.spec("explainErrorEnabled", True, _("Explication automatique d'erreurs"))
        self.spec("summarizeUrlsEnabled", True, _("Analyse automatique de liens"))
        # Paramètres avancés
        self.spec("resumeThreshold", 500, _("Longueur minimale pour résumé (mots)"))
        # Reconnaissance d'interface
        self.spec("uiDetectionEnabled", True, _("Activer la reconnaissance d'interface Manus"))
        self.spec("autoNavigationEnabled", True, _("Activer la navigation automatique"))

config.conf.defineSection("manusAssistant", ManusAssistantConfig)

class GlobalPlugin(globalPluginHandler.GlobalPlugin):

    def __init__(self):
        super(GlobalPlugin, self).__init__()
        ui.message(_("Manus Assistant NVDA Add-on enrichi avec reconnaissance d'interface chargé."))
        self.manus_client = None
        self.action_manager = None
        self.context_detector = None
        self.ui_detector = None
        self.ui_interaction_manager = None
        self.ui_navigator = None
        self._initialize_components()

    def _initialize_components(self):
        """Initialise tous les composants du module."""
        api_key = config.conf["manusAssistant"]["apiKey"]
        if api_key:
            self.manus_client = manus_api_client.ManusAPIClient(api_key)
            
            # Créer le gestionnaire d'actions
            self.action_manager = action_manager.ActionManager(
                self.manus_client, 
                config.conf["manusAssistant"]
            )
            
            # Créer et activer le détecteur de contexte
            self.context_detector = context_detector.ContextDetector(self.action_manager)
            if config.conf["manusAssistant"]["autoResponsesEnabled"]:
                self.context_detector.enable()
                
            # Créer et activer le détecteur d'interface UI
            if config.conf["manusAssistant"]["uiDetectionEnabled"]:
                self.ui_detector = ui_detector.ManusUIDetector()
                self.ui_detector.enable()
                
                # Créer le gestionnaire d'interactions UI
                self.ui_interaction_manager = ui_interaction.ManusUIInteractionManager(self.ui_detector)
                self.ui_navigator = ui_interaction.ManusUINavigator(self.ui_detector)
        else:
            ui.message(_("Avertissement : Clé API Manus non configurée. Veuillez la définir dans les paramètres de Manus Assistant."))

    def terminate(self):
        """Nettoie les ressources lors de la fermeture."""
        if self.context_detector:
            self.context_detector.disable()
        if self.ui_detector:
            self.ui_detector.disable()
        ui.message(_("Manus Assistant NVDA Add-on déchargé."))
        super(GlobalPlugin, self).terminate()

    def script_sayHello(self, gesture):
        ui.message(_("Bonjour de Manus AI enrichi avec reconnaissance d'interface!"))

    script_sayHello.__doc__ = _("Dit bonjour de Manus AI.")

    def script_openConfig(self, gesture):
        from gui import settingsDialogs
        settingsDialogs.SettingsDialog(self, config.conf["manusAssistant"])
        # Re-initialiser les composants après la modification de la configuration
        self._initialize_components()

    script_openConfig.__doc__ = _("Ouvre la boîte de dialogue de configuration de Manus Assistant.")

    def script_readSelectedTextWithManus(self, gesture):
        if not self.manus_client:
            ui.message(_("Erreur : Clé API Manus non configurée."))
            return

        selected_text = api.getSelectedText()
        if not selected_text:
            ui.message(_("Aucun texte sélectionné."))
            return

        ui.message(_("Demande de synthèse vocale à Manus AI..."))

        def tts_thread():
            audio_file_path = self.manus_client.text_to_speech(selected_text)
            if audio_file_path:
                ui.message(_("Synthèse vocale de Manus AI terminée. Lecture du fichier audio..."))
                self.manus_client.play_audio_file(audio_file_path)
            else:
                ui.message(_("Échec de la synthèse vocale avec Manus AI."))

        threading.Thread(target=tts_thread).start()

    script_readSelectedTextWithManus.__doc__ = _("Lit le texte sélectionné en utilisant la synthèse vocale de Manus AI.")

    def script_getAssistanceForSelectedText(self, gesture):
        if not self.manus_client:
            ui.message(_("Erreur : Clé API Manus non configurée."))
            return

        selected_text = api.getSelectedText()
        if not selected_text:
            ui.message(_("Aucun texte sélectionné."))
            return

        ui.message(_("Demande d'assistance à Manus AI..."))

        def assistance_thread():
            response_text = self.manus_client.get_assistance(selected_text)
            if response_text:
                ui.message(_("Réponse de Manus AI : ") + response_text)
            else:
                ui.message(_("Échec de l'obtention d'assistance de Manus AI."))

        threading.Thread(target=assistance_thread).start()

    script_getAssistanceForSelectedText.__doc__ = _("Obtient de l'assistance de Manus AI pour le texte sélectionné.")

    # Scripts pour les réponses automatiques
    def script_executeAutoResume(self, gesture):
        if self.action_manager:
            self.action_manager.execute_action("resume_document")

    script_executeAutoResume.__doc__ = _("Exécute le résumé automatique en attente.")

    def script_executeAutoTranslate(self, gesture):
        if self.action_manager:
            self.action_manager.execute_action("translate_text")

    script_executeAutoTranslate.__doc__ = _("Exécute la traduction automatique en attente.")

    def script_executeAutoDefine(self, gesture):
        if self.action_manager:
            self.action_manager.execute_action("define_words")

    script_executeAutoDefine.__doc__ = _("Exécute les définitions automatiques en attente.")

    def script_executeAutoExplainError(self, gesture):
        if self.action_manager:
            self.action_manager.execute_action("explain_error")

    script_executeAutoExplainError.__doc__ = _("Exécute l'explication d'erreur automatique en attente.")

    def script_executeAutoAnalyzeUrls(self, gesture):
        if self.action_manager:
            self.action_manager.execute_action("summarize_urls")

    script_executeAutoAnalyzeUrls.__doc__ = _("Exécute l'analyse de liens automatique en attente.")

    def script_toggleAutoResponses(self, gesture):
        """Active ou désactive les réponses automatiques."""
        current_state = config.conf["manusAssistant"]["autoResponsesEnabled"]
        new_state = not current_state
        config.conf["manusAssistant"]["autoResponsesEnabled"] = new_state
        
        if self.context_detector:
            if new_state:
                self.context_detector.enable()
                ui.message(_("Réponses automatiques activées."))
            else:
                self.context_detector.disable()
                ui.message(_("Réponses automatiques désactivées."))

    script_toggleAutoResponses.__doc__ = _("Active ou désactive les réponses automatiques.")

    def script_clearPendingActions(self, gesture):
        """Efface toutes les actions automatiques en attente."""
        if self.action_manager:
            self.action_manager.clear_pending_actions()
            ui.message(_("Actions automatiques en attente effacées."))

    script_clearPendingActions.__doc__ = _("Efface toutes les actions automatiques en attente.")

    def script_listPendingActions(self, gesture):
        """Liste les actions automatiques en attente."""
        if self.action_manager:
            pending = self.action_manager.get_pending_actions()
            if pending:
                actions_str = ", ".join(pending)
                ui.message(_("Actions en attente : ") + actions_str)
            else:
                ui.message(_("Aucune action automatique en attente."))

    script_listPendingActions.__doc__ = _("Liste les actions automatiques en attente.")

    # NOUVEAUX Scripts pour l'interaction avec l'interface Manus
    def script_manusQuickSend(self, gesture):
        """Envoi rapide de message à Manus."""
        if not self.ui_interaction_manager:
            ui.message(_("Reconnaissance d'interface Manus non activée."))
            return
            
        selected_text = api.getSelectedText()
        if selected_text:
            self.ui_interaction_manager.send_message(selected_text)
        else:
            ui.message(_("Sélectionnez du texte à envoyer à Manus."))

    script_manusQuickSend.__doc__ = _("Envoie le texte sélectionné directement à Manus.")

    def script_manusNewChat(self, gesture):
        """Démarre une nouvelle conversation Manus."""
        if not self.ui_interaction_manager:
            ui.message(_("Reconnaissance d'interface Manus non activée."))
            return
        self.ui_interaction_manager.start_new_chat()

    script_manusNewChat.__doc__ = _("Démarre une nouvelle conversation Manus.")

    def script_manusOpenSettings(self, gesture):
        """Ouvre les paramètres Manus."""
        if not self.ui_interaction_manager:
            ui.message(_("Reconnaissance d'interface Manus non activée."))
            return
        self.ui_interaction_manager.open_settings()

    script_manusOpenSettings.__doc__ = _("Ouvre les paramètres Manus.")

    def script_manusOpenHistory(self, gesture):
        """Ouvre l'historique Manus."""
        if not self.ui_interaction_manager:
            ui.message(_("Reconnaissance d'interface Manus non activée."))
            return
        self.ui_interaction_manager.open_history()

    script_manusOpenHistory.__doc__ = _("Ouvre l'historique des conversations Manus.")

    def script_manusUploadFile(self, gesture):
        """Déclenche l'upload de fichier Manus."""
        if not self.ui_interaction_manager:
            ui.message(_("Reconnaissance d'interface Manus non activée."))
            return
        self.ui_interaction_manager.upload_file()

    script_manusUploadFile.__doc__ = _("Déclenche l'upload de fichier vers Manus.")

    def script_manusInterfaceStatus(self, gesture):
        """Annonce le statut de l'interface Manus."""
        if not self.ui_interaction_manager:
            ui.message(_("Reconnaissance d'interface Manus non activée."))
            return
        status = self.ui_interaction_manager.get_interface_status()
        ui.message(status)

    script_manusInterfaceStatus.__doc__ = _("Annonce le statut de l'interface Manus.")

    def script_manusListElements(self, gesture):
        """Liste les éléments détectés de l'interface Manus."""
        if not self.ui_interaction_manager:
            ui.message(_("Reconnaissance d'interface Manus non activée."))
            return
        elements = self.ui_interaction_manager.list_available_elements()
        ui.message(elements)

    script_manusListElements.__doc__ = _("Liste tous les éléments détectés de l'interface Manus.")

    # Scripts de navigation dans l'interface Manus
    def script_manusNextElement(self, gesture):
        """Navigue vers l'élément Manus suivant."""
        if not self.ui_navigator:
            ui.message(_("Navigation d'interface Manus non activée."))
            return
        self.ui_navigator.next_element()

    script_manusNextElement.__doc__ = _("Navigue vers l'élément Manus suivant.")

    def script_manusPreviousElement(self, gesture):
        """Navigue vers l'élément Manus précédent."""
        if not self.ui_navigator:
            ui.message(_("Navigation d'interface Manus non activée."))
            return
        self.ui_navigator.previous_element()

    script_manusPreviousElement.__doc__ = _("Navigue vers l'élément Manus précédent.")

    def script_manusActivateElement(self, gesture):
        """Active l'élément Manus actuellement sélectionné."""
        if not self.ui_navigator:
            ui.message(_("Navigation d'interface Manus non activée."))
            return
        self.ui_navigator.activate_current_element()

    script_manusActivateElement.__doc__ = _("Active l'élément Manus actuellement sélectionné.")

    def script_manusGoToInput(self, gesture):
        """Va directement au champ de saisie Manus."""
        if not self.ui_navigator:
            ui.message(_("Navigation d'interface Manus non activée."))
            return
        self.ui_navigator.jump_to_function("main_input")

    script_manusGoToInput.__doc__ = _("Va directement au champ de saisie Manus.")

    def script_manusGoToSend(self, gesture):
        """Va directement au bouton d'envoi Manus."""
        if not self.ui_navigator:
            ui.message(_("Navigation d'interface Manus non activée."))
            return
        self.ui_navigator.jump_to_function("send")

    script_manusGoToSend.__doc__ = _("Va directement au bouton d'envoi Manus.")

    def script_toggleUIDetection(self, gesture):
        """Active ou désactive la reconnaissance d'interface Manus."""
        current_state = config.conf["manusAssistant"]["uiDetectionEnabled"]
        new_state = not current_state
        config.conf["manusAssistant"]["uiDetectionEnabled"] = new_state
        
        if new_state:
            if not self.ui_detector:
                self.ui_detector = ui_detector.ManusUIDetector()
                self.ui_interaction_manager = ui_interaction.ManusUIInteractionManager(self.ui_detector)
                self.ui_navigator = ui_interaction.ManusUINavigator(self.ui_detector)
            self.ui_detector.enable()
            ui.message(_("Reconnaissance d'interface Manus activée."))
        else:
            if self.ui_detector:
                self.ui_detector.disable()
            ui.message(_("Reconnaissance d'interface Manus désactivée."))

    script_toggleUIDetection.__doc__ = _("Active ou désactive la reconnaissance d'interface Manus.")

    __gestures = {
        # Raccourcis existants
        "kb:NVDA+m": "sayHello",
        "kb:NVDA+control+m": "openConfig",
        "kb:NVDA+shift+s": "readSelectedTextWithManus",
        "kb:NVDA+shift+a": "getAssistanceForSelectedText",
        
        # Raccourcis pour les réponses automatiques
        "kb:NVDA+alt+r": "executeAutoResume",
        "kb:NVDA+alt+t": "executeAutoTranslate",
        "kb:NVDA+alt+d": "executeAutoDefine",
        "kb:NVDA+alt+e": "executeAutoExplainError",
        "kb:NVDA+alt+u": "executeAutoAnalyzeUrls",
        
        # Gestion des réponses automatiques
        "kb:NVDA+control+alt+a": "toggleAutoResponses",
        "kb:NVDA+control+alt+c": "clearPendingActions",
        "kb:NVDA+control+alt+l": "listPendingActions",
        
        # NOUVEAUX raccourcis pour l'interaction avec l'interface Manus
        "kb:NVDA+shift+enter": "manusQuickSend",
        "kb:NVDA+control+n": "manusNewChat",
        "kb:NVDA+control+shift+s": "manusOpenSettings",
        "kb:NVDA+control+h": "manusOpenHistory",
        "kb:NVDA+control+u": "manusUploadFile",
        
        # Statut et informations
        "kb:NVDA+control+i": "manusInterfaceStatus",
        "kb:NVDA+control+shift+l": "manusListElements",
        
        # Navigation dans l'interface Manus
        "kb:NVDA+control+rightArrow": "manusNextElement",
        "kb:NVDA+control+leftArrow": "manusPreviousElement",
        "kb:NVDA+control+space": "manusActivateElement",
        "kb:NVDA+control+1": "manusGoToInput",
        "kb:NVDA+control+2": "manusGoToSend",
        
        # Gestion de la reconnaissance d'interface
        "kb:NVDA+control+alt+u": "toggleUIDetection",
    }
