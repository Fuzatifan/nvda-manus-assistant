import ui
import threading
import time
from typing import Optional, List
from . import ui_detector

def _(text):
    return text

class ManusUIInteractionManager:
    """Gestionnaire d'interactions avec l'interface Manus."""
    
    def __init__(self, ui_detector_instance: ui_detector.ManusUIDetector):
        self.ui_detector = ui_detector_instance
        self.last_interaction = 0
        self.interaction_history = []
        
    def send_message(self, message: str) -> bool:
        """Envoie un message via l'interface Manus."""
        try:
            # Trouver le champ de saisie
            text_input = self.ui_detector.ui_model.get_text_input()
            if not text_input:
                ui.message(_("Champ de saisie Manus non trouvé."))
                return False
                
            # Saisir le message
            if not text_input.set_text(message):
                ui.message(_("Impossible de saisir le message."))
                return False
                
            # Trouver et cliquer le bouton d'envoi
            send_button = self.ui_detector.ui_model.get_send_button()
            if not send_button:
                ui.message(_("Bouton d'envoi Manus non trouvé."))
                return False
                
            if not send_button.click():
                ui.message(_("Impossible de cliquer sur le bouton d'envoi."))
                return False
                
            # Enregistrer l'interaction
            self._record_interaction("send_message", {"message": message})
            ui.message(_("Message envoyé à Manus."))
            return True
            
        except Exception as e:
            ui.message(_("Erreur lors de l'envoi du message : ") + str(e))
            return False
            
    def start_new_chat(self) -> bool:
        """Démarre une nouvelle conversation."""
        try:
            new_chat_buttons = self.ui_detector.ui_model.get_elements_by_function("new_chat")
            if not new_chat_buttons:
                ui.message(_("Bouton 'Nouveau chat' non trouvé."))
                return False
                
            button = new_chat_buttons[0]
            if not button.click():
                ui.message(_("Impossible de cliquer sur 'Nouveau chat'."))
                return False
                
            self._record_interaction("new_chat")
            ui.message(_("Nouvelle conversation démarrée."))
            return True
            
        except Exception as e:
            ui.message(_("Erreur lors du démarrage d'une nouvelle conversation : ") + str(e))
            return False
            
    def open_settings(self) -> bool:
        """Ouvre les paramètres Manus."""
        try:
            settings_buttons = self.ui_detector.ui_model.get_elements_by_function("settings")
            if not settings_buttons:
                ui.message(_("Bouton 'Paramètres' non trouvé."))
                return False
                
            button = settings_buttons[0]
            if not button.click():
                ui.message(_("Impossible d'ouvrir les paramètres."))
                return False
                
            self._record_interaction("open_settings")
            ui.message(_("Paramètres Manus ouverts."))
            return True
            
        except Exception as e:
            ui.message(_("Erreur lors de l'ouverture des paramètres : ") + str(e))
            return False
            
    def open_history(self) -> bool:
        """Ouvre l'historique des conversations."""
        try:
            history_buttons = self.ui_detector.ui_model.get_elements_by_function("history")
            if not history_buttons:
                ui.message(_("Bouton 'Historique' non trouvé."))
                return False
                
            button = history_buttons[0]
            if not button.click():
                ui.message(_("Impossible d'ouvrir l'historique."))
                return False
                
            self._record_interaction("open_history")
            ui.message(_("Historique des conversations ouvert."))
            return True
            
        except Exception as e:
            ui.message(_("Erreur lors de l'ouverture de l'historique : ") + str(e))
            return False
            
    def upload_file(self) -> bool:
        """Déclenche l'upload d'un fichier."""
        try:
            upload_buttons = self.ui_detector.ui_model.get_elements_by_function("file_upload")
            if not upload_buttons:
                ui.message(_("Bouton d'upload de fichier non trouvé."))
                return False
                
            button = upload_buttons[0]
            if not button.click():
                ui.message(_("Impossible de déclencher l'upload de fichier."))
                return False
                
            self._record_interaction("upload_file")
            ui.message(_("Dialogue d'upload de fichier ouvert."))
            return True
            
        except Exception as e:
            ui.message(_("Erreur lors de l'upload de fichier : ") + str(e))
            return False
            
    def navigate_to_element(self, function: str) -> bool:
        """Navigue vers un élément spécifique de l'interface."""
        try:
            elements = self.ui_detector.ui_model.get_elements_by_function(function)
            if not elements:
                ui.message(_("Élément '{}' non trouvé.").format(function))
                return False
                
            element = elements[0]
            # Donner le focus à l'élément
            try:
                element.nvda_object.setFocus()
                ui.message(_("Navigation vers '{}'.").format(element.name or function))
                return True
            except:
                ui.message(_("Impossible de naviguer vers '{}'.").format(function))
                return False
                
        except Exception as e:
            ui.message(_("Erreur lors de la navigation : ") + str(e))
            return False
            
    def get_interface_status(self) -> str:
        """Retourne le statut actuel de l'interface Manus."""
        try:
            model = self.ui_detector.ui_model
            
            if not model.is_manus_active:
                return _("Interface Manus non détectée.")
                
            status_parts = []
            status_parts.append(_("Interface Manus active (contexte: {}).").format(model.current_context))
            status_parts.append(_("{} éléments détectés.").format(len(model.elements)))
            
            # Vérifier la disponibilité des éléments principaux
            main_elements = {
                "Champ de saisie": model.get_text_input(),
                "Bouton d'envoi": model.get_send_button(),
                "Nouveau chat": model.get_elements_by_function("new_chat"),
                "Paramètres": model.get_elements_by_function("settings"),
            }
            
            available = []
            missing = []
            
            for name, element in main_elements.items():
                if element:
                    available.append(name)
                else:
                    missing.append(name)
                    
            if available:
                status_parts.append(_("Éléments disponibles : {}.").format(", ".join(available)))
            if missing:
                status_parts.append(_("Éléments manquants : {}.").format(", ".join(missing)))
                
            return " ".join(status_parts)
            
        except Exception as e:
            return _("Erreur lors de la vérification du statut : ") + str(e)
            
    def list_available_elements(self) -> str:
        """Liste tous les éléments disponibles dans l'interface."""
        try:
            elements = self.ui_detector.ui_model.elements
            if not elements:
                return _("Aucun élément Manus détecté.")
                
            element_list = []
            for element in elements:
                status = _("activé") if element.is_enabled else _("désactivé")
                focus_status = _(" (focus)") if element.is_focused else ""
                element_list.append(_("{} : {} ({}){}").format(
                    element.function, 
                    element.name or _("sans nom"), 
                    status,
                    focus_status
                ))
                
            return _("Éléments détectés : ") + "; ".join(element_list)
            
        except Exception as e:
            return _("Erreur lors de la liste des éléments : ") + str(e)
            
    def quick_send(self, message: str) -> bool:
        """Envoi rapide d'un message prédéfini."""
        predefined_messages = {
            "aide": _("Peux-tu m'aider ?"),
            "merci": _("Merci beaucoup !"),
            "resume": _("Peux-tu résumer cela ?"),
            "traduis": _("Peux-tu traduire cela en français ?"),
            "explique": _("Peux-tu expliquer cela plus simplement ?"),
        }
        
        if message.lower() in predefined_messages:
            return self.send_message(predefined_messages[message.lower()])
        else:
            return self.send_message(message)
            
    def _record_interaction(self, action: str, metadata: dict = None):
        """Enregistre une interaction pour l'historique."""
        interaction = {
            "timestamp": time.time(),
            "action": action,
            "metadata": metadata or {}
        }
        
        self.interaction_history.append(interaction)
        self.last_interaction = time.time()
        
        # Limiter l'historique à 100 entrées
        if len(self.interaction_history) > 100:
            self.interaction_history = self.interaction_history[-100:]
            
    def get_interaction_history(self, limit: int = 10) -> List[dict]:
        """Retourne l'historique des interactions récentes."""
        return self.interaction_history[-limit:] if self.interaction_history else []

class ManusUINavigator:
    """Navigateur spécialisé pour l'interface Manus."""
    
    def __init__(self, ui_detector_instance: ui_detector.ManusUIDetector):
        self.ui_detector = ui_detector_instance
        self.current_element_index = 0
        
    def next_element(self) -> bool:
        """Navigue vers l'élément suivant."""
        elements = self.ui_detector.ui_model.elements
        if not elements:
            ui.message(_("Aucun élément Manus disponible."))
            return False
            
        self.current_element_index = (self.current_element_index + 1) % len(elements)
        element = elements[self.current_element_index]
        
        try:
            element.nvda_object.setFocus()
            ui.message(_("Élément {} : {} ({})").format(
                self.current_element_index + 1,
                element.name or element.function,
                element.element_type
            ))
            return True
        except:
            return self.next_element()  # Essayer l'élément suivant
            
    def previous_element(self) -> bool:
        """Navigue vers l'élément précédent."""
        elements = self.ui_detector.ui_model.elements
        if not elements:
            ui.message(_("Aucun élément Manus disponible."))
            return False
            
        self.current_element_index = (self.current_element_index - 1) % len(elements)
        element = elements[self.current_element_index]
        
        try:
            element.nvda_object.setFocus()
            ui.message(_("Élément {} : {} ({})").format(
                self.current_element_index + 1,
                element.name or element.function,
                element.element_type
            ))
            return True
        except:
            return self.previous_element()  # Essayer l'élément précédent
            
    def activate_current_element(self) -> bool:
        """Active l'élément actuellement sélectionné."""
        elements = self.ui_detector.ui_model.elements
        if not elements or self.current_element_index >= len(elements):
            ui.message(_("Aucun élément sélectionné."))
            return False
            
        element = elements[self.current_element_index]
        if element.click():
            ui.message(_("Élément '{}' activé.").format(element.name or element.function))
            return True
        else:
            ui.message(_("Impossible d'activer l'élément."))
            return False
            
    def jump_to_function(self, function: str) -> bool:
        """Saute directement à un élément par sa fonction."""
        elements = self.ui_detector.ui_model.get_elements_by_function(function)
        if not elements:
            ui.message(_("Fonction '{}' non trouvée.").format(function))
            return False
            
        element = elements[0]
        # Trouver l'index de cet élément
        all_elements = self.ui_detector.ui_model.elements
        try:
            self.current_element_index = all_elements.index(element)
            element.nvda_object.setFocus()
            ui.message(_("Navigation vers '{}'.").format(element.name or function))
            return True
        except:
            ui.message(_("Impossible de naviguer vers '{}'.").format(function))
            return False
