import ui
import threading
import time
from . import manus_api_client

def _(text):
    return text

class ActionManager:
    """Gestionnaire d'actions pour les réponses automatiques."""
    
    def __init__(self, manus_client, config):
        self.manus_client = manus_client
        self.config = config
        self.pending_actions = {}
        self.last_proposal_time = 0
        
    def propose_action(self, action_type, context):
        """Propose une action à l'utilisateur."""
        if not self.config.get("auto_responses_enabled", True):
            return
            
        # Éviter les propositions trop fréquentes
        current_time = time.time()
        if current_time - self.last_proposal_time < 3.0:
            return
            
        self.last_proposal_time = current_time
        
        # Vérifier si ce type d'action est activé
        if not self.config.get(f"{action_type}_enabled", True):
            return
            
        # Stocker l'action en attente
        self.pending_actions[action_type] = context
        
        # Annoncer la proposition à l'utilisateur
        message = self._get_proposal_message(action_type, context)
        ui.message(message)
        
    def execute_action(self, action_type):
        """Exécute une action en attente."""
        if action_type not in self.pending_actions:
            ui.message(_("Aucune action de ce type en attente."))
            return
            
        context = self.pending_actions[action_type]
        del self.pending_actions[action_type]
        
        if not self.manus_client:
            ui.message(_("Erreur : Client Manus AI non configuré."))
            return
            
        # Exécuter l'action dans un thread séparé
        threading.Thread(target=self._execute_action_thread, args=(action_type, context)).start()
        
    def _execute_action_thread(self, action_type, context):
        """Exécute une action dans un thread séparé."""
        try:
            if action_type == "resume_document":
                self._execute_resume_document(context)
            elif action_type == "translate_text":
                self._execute_translate_text(context)
            elif action_type == "define_words":
                self._execute_define_words(context)
            elif action_type == "explain_error":
                self._execute_explain_error(context)
            elif action_type == "summarize_urls":
                self._execute_summarize_urls(context)
            else:
                ui.message(_("Type d'action non reconnu."))
        except Exception as e:
            ui.message(_("Erreur lors de l'exécution de l'action : ") + str(e))
            
    def _execute_resume_document(self, context):
        """Exécute l'action de résumé de document."""
        ui.message(_("Génération du résumé en cours..."))
        
        text = context.get("text", "")
        if len(text) > 3000:  # Limiter la taille pour l'API
            text = text[:3000] + "..."
            
        prompt = f"Résume ce document en français en quelques phrases clés :\n\n{text}"
        response = self.manus_client.get_assistance(prompt)
        
        if response:
            ui.message(_("Résumé du document : ") + response)
            # Optionnel : lecture audio du résumé
            if self.config.get("audio_responses", True):
                audio_file = self.manus_client.text_to_speech(response)
                if audio_file:
                    self.manus_client.play_audio_file(audio_file)
        else:
            ui.message(_("Impossible de générer le résumé."))
            
    def _execute_translate_text(self, context):
        """Exécute l'action de traduction de texte."""
        ui.message(_("Traduction en cours..."))
        
        text = context.get("text", "")
        prompt = f"Traduis ce texte en français :\n\n{text}"
        response = self.manus_client.get_assistance(prompt)
        
        if response:
            ui.message(_("Traduction : ") + response)
            if self.config.get("audio_responses", True):
                audio_file = self.manus_client.text_to_speech(response)
                if audio_file:
                    self.manus_client.play_audio_file(audio_file)
        else:
            ui.message(_("Impossible de traduire le texte."))
            
    def _execute_define_words(self, context):
        """Exécute l'action de définition de mots."""
        ui.message(_("Recherche de définitions..."))
        
        words = context.get("words", [])
        if not words:
            ui.message(_("Aucun mot à définir."))
            return
            
        words_str = ", ".join(words)
        prompt = f"Définis brièvement ces mots ou acronymes en français : {words_str}"
        response = self.manus_client.get_assistance(prompt)
        
        if response:
            ui.message(_("Définitions : ") + response)
            if self.config.get("audio_responses", True):
                audio_file = self.manus_client.text_to_speech(response)
                if audio_file:
                    self.manus_client.play_audio_file(audio_file)
        else:
            ui.message(_("Impossible d'obtenir les définitions."))
            
    def _execute_explain_error(self, context):
        """Exécute l'action d'explication d'erreur."""
        ui.message(_("Analyse de l'erreur en cours..."))
        
        text = context.get("text", "")
        prompt = f"Explique cette erreur en français et propose des solutions possibles :\n\n{text}"
        response = self.manus_client.get_assistance(prompt)
        
        if response:
            ui.message(_("Explication de l'erreur : ") + response)
            if self.config.get("audio_responses", True):
                audio_file = self.manus_client.text_to_speech(response)
                if audio_file:
                    self.manus_client.play_audio_file(audio_file)
        else:
            ui.message(_("Impossible d'expliquer l'erreur."))
            
    def _execute_summarize_urls(self, context):
        """Exécute l'action de résumé d'URLs."""
        ui.message(_("Analyse des liens en cours..."))
        
        text = context.get("text", "")
        prompt = f"Identifie et résume brièvement le contenu probable de ces liens :\n\n{text}"
        response = self.manus_client.get_assistance(prompt)
        
        if response:
            ui.message(_("Analyse des liens : ") + response)
            if self.config.get("audio_responses", True):
                audio_file = self.manus_client.text_to_speech(response)
                if audio_file:
                    self.manus_client.play_audio_file(audio_file)
        else:
            ui.message(_("Impossible d'analyser les liens."))
            
    def _get_proposal_message(self, action_type, context):
        """Génère le message de proposition pour un type d'action."""
        messages = {
            "resume_document": _("Résumé automatique disponible. Appuyez sur NVDA+Alt+R pour l'entendre."),
            "translate_text": _("Traduction automatique disponible. Appuyez sur NVDA+Alt+T pour l'entendre."),
            "define_words": _("Définitions automatiques disponibles. Appuyez sur NVDA+Alt+D pour les entendre."),
            "explain_error": _("Explication d'erreur automatique disponible. Appuyez sur NVDA+Alt+E pour l'entendre."),
            "summarize_urls": _("Analyse de liens automatique disponible. Appuyez sur NVDA+Alt+U pour l'entendre.")
        }
        
        return messages.get(action_type, _("Action automatique disponible."))
        
    def clear_pending_actions(self):
        """Efface toutes les actions en attente."""
        self.pending_actions.clear()
        
    def get_pending_actions(self):
        """Retourne la liste des actions en attente."""
        return list(self.pending_actions.keys())
