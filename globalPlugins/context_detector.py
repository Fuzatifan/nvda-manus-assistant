import api
import controlTypes
import eventHandler
import re
import threading
import time

def _(text):
    return text

class ContextDetector:
    """Détecteur de contexte pour identifier les opportunités de réponses automatiques."""
    
    def __init__(self, action_manager):
        self.action_manager = action_manager
        self.last_focus_time = 0
        self.last_focus_object = None
        self.enabled = True
        
    def enable(self):
        """Active la détection de contexte."""
        self.enabled = True
        eventHandler.requestEvents("gainFocus", api.getFocusObject(), self._on_gain_focus)
        eventHandler.requestEvents("valueChange", api.getFocusObject(), self._on_value_change)
        eventHandler.requestEvents("nameChange", api.getFocusObject(), self._on_name_change)
        
    def disable(self):
        """Désactive la détection de contexte."""
        self.enabled = False
        
    def _on_gain_focus(self, obj, nextHandler):
        """Gestionnaire d'événement pour gainFocus."""
        if not self.enabled:
            nextHandler()
            return
            
        current_time = time.time()
        
        # Éviter les déclenchements trop fréquents
        if current_time - self.last_focus_time < 1.0:
            nextHandler()
            return
            
        self.last_focus_time = current_time
        self.last_focus_object = obj
        
        # Analyser le contexte de l'objet qui a gagné le focus
        self._analyze_object_context(obj)
        
        nextHandler()
        
    def _on_value_change(self, obj, nextHandler):
        """Gestionnaire d'événement pour valueChange."""
        if not self.enabled:
            nextHandler()
            return
            
        # Analyser les changements de valeur pour détecter de nouveaux contenus
        if hasattr(obj, 'value') and obj.value:
            self._analyze_text_content(obj.value, "value_change")
            
        nextHandler()
        
    def _on_name_change(self, obj, nextHandler):
        """Gestionnaire d'événement pour nameChange."""
        if not self.enabled:
            nextHandler()
            return
            
        # Analyser les changements de nom pour détecter de nouveaux contenus
        if hasattr(obj, 'name') and obj.name:
            self._analyze_text_content(obj.name, "name_change")
            
        nextHandler()
        
    def _analyze_object_context(self, obj):
        """Analyse le contexte d'un objet pour identifier les opportunités d'actions automatiques."""
        if not obj:
            return
            
        # Vérifier si c'est un document
        if hasattr(obj, 'role') and obj.role == controlTypes.Role.DOCUMENT:
            self._analyze_document_context(obj)
            
        # Vérifier si c'est un champ de texte avec du contenu
        elif hasattr(obj, 'role') and obj.role in [controlTypes.Role.EDITABLETEXT, controlTypes.Role.TEXTFRAME]:
            self._analyze_text_field_context(obj)
            
        # Vérifier si c'est une boîte de dialogue d'erreur
        elif hasattr(obj, 'role') and obj.role == controlTypes.Role.DIALOG:
            self._analyze_dialog_context(obj)
            
    def _analyze_document_context(self, obj):
        """Analyse le contexte d'un document."""
        try:
            # Obtenir le contenu du document
            content = self._get_object_text(obj)
            if content and len(content) > 500:  # Seuil configurable
                self.action_manager.propose_action("resume_document", {
                    "text": content,
                    "object": obj,
                    "source": "document"
                })
        except Exception as e:
            print(f"Erreur lors de l'analyse du document: {e}")
            
    def _analyze_text_field_context(self, obj):
        """Analyse le contexte d'un champ de texte."""
        try:
            content = self._get_object_text(obj)
            if content:
                # Détecter les langues étrangères (simple heuristique)
                if self._detect_foreign_language(content):
                    self.action_manager.propose_action("translate_text", {
                        "text": content,
                        "object": obj,
                        "source": "text_field"
                    })
                    
                # Détecter les mots complexes ou acronymes
                complex_words = self._detect_complex_words(content)
                if complex_words:
                    self.action_manager.propose_action("define_words", {
                        "words": complex_words,
                        "text": content,
                        "object": obj,
                        "source": "text_field"
                    })
        except Exception as e:
            print(f"Erreur lors de l'analyse du champ de texte: {e}")
            
    def _analyze_dialog_context(self, obj):
        """Analyse le contexte d'une boîte de dialogue."""
        try:
            content = self._get_object_text(obj)
            if content and self._is_error_message(content):
                self.action_manager.propose_action("explain_error", {
                    "text": content,
                    "object": obj,
                    "source": "error_dialog"
                })
        except Exception as e:
            print(f"Erreur lors de l'analyse de la boîte de dialogue: {e}")
            
    def _analyze_text_content(self, text, source):
        """Analyse générique du contenu textuel."""
        if not text or len(text) < 10:
            return
            
        # Détecter les URLs
        if self._contains_urls(text):
            self.action_manager.propose_action("summarize_urls", {
                "text": text,
                "source": source
            })
            
    def _get_object_text(self, obj):
        """Extrait le texte d'un objet NVDA."""
        text_parts = []
        
        if hasattr(obj, 'name') and obj.name:
            text_parts.append(obj.name)
            
        if hasattr(obj, 'value') and obj.value:
            text_parts.append(obj.value)
            
        if hasattr(obj, 'description') and obj.description:
            text_parts.append(obj.description)
            
        # Pour les documents, essayer d'obtenir plus de contenu
        if hasattr(obj, 'role') and obj.role == controlTypes.Role.DOCUMENT:
            try:
                # Utiliser la navigation d'objets pour obtenir plus de contenu
                navigator = obj.makeTextInfo("all")
                if navigator:
                    text_parts.append(navigator.text)
            except:
                pass
                
        return " ".join(text_parts)
        
    def _detect_foreign_language(self, text):
        """Détecte si le texte contient une langue étrangère (heuristique simple)."""
        # Mots français communs
        french_words = ["le", "la", "les", "de", "du", "des", "et", "ou", "est", "sont", "avec", "pour", "dans", "sur"]
        
        words = text.lower().split()
        if len(words) < 5:
            return False
            
        french_count = sum(1 for word in words if word in french_words)
        return french_count / len(words) < 0.1  # Moins de 10% de mots français
        
    def _detect_complex_words(self, text):
        """Détecte les mots complexes ou les acronymes."""
        words = re.findall(r'\b[A-Z]{2,}\b|\b\w{10,}\b', text)  # Acronymes ou mots longs
        return words[:3]  # Limiter à 3 mots pour éviter le spam
        
    def _is_error_message(self, text):
        """Détecte si le texte est un message d'erreur."""
        error_keywords = ["erreur", "error", "exception", "échec", "failed", "impossible", "cannot", "unable"]
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in error_keywords)
        
    def _contains_urls(self, text):
        """Détecte si le texte contient des URLs."""
        url_pattern = r'https?://\S+|www\.\S+'
        return bool(re.search(url_pattern, text))
