import api
import controlTypes
import eventHandler
import re
import threading
import time
import winUser
from typing import List, Dict, Optional

def _(text):
    return text

class ManusUIElement:
    """Représente un élément de l'interface Manus."""
    
    def __init__(self, nvda_object, element_type: str, function: str, metadata: Dict = None):
        self.nvda_object = nvda_object
        self.element_type = element_type  # "button", "textfield", "menu", etc.
        self.function = function  # "send", "new_chat", "settings", etc.
        self.metadata = metadata or {}
        self.last_updated = time.time()
        
    @property
    def name(self):
        """Nom de l'élément."""
        return getattr(self.nvda_object, 'name', '')
        
    @property
    def value(self):
        """Valeur de l'élément (pour les champs de texte)."""
        return getattr(self.nvda_object, 'value', '')
        
    @property
    def description(self):
        """Description de l'élément."""
        return getattr(self.nvda_object, 'description', '')
        
    @property
    def is_enabled(self):
        """Indique si l'élément est activé."""
        try:
            return not (controlTypes.State.UNAVAILABLE in self.nvda_object.states)
        except:
            return True
            
    @property
    def is_focused(self):
        """Indique si l'élément a le focus."""
        try:
            return controlTypes.State.FOCUSED in self.nvda_object.states
        except:
            return False
            
    def click(self):
        """Clique sur l'élément."""
        try:
            self.nvda_object.doAction()
            return True
        except:
            try:
                # Fallback : simulation de clic
                location = self.nvda_object.location
                if location:
                    winUser.setCursorPos(location.center.x, location.center.y)
                    winUser.mouse_event(winUser.MOUSEEVENTF_LEFTDOWN, 0, 0, None, None)
                    winUser.mouse_event(winUser.MOUSEEVENTF_LEFTUP, 0, 0, None, None)
                    return True
            except:
                return False
                
    def set_text(self, text: str):
        """Définit le texte de l'élément (pour les champs de texte)."""
        try:
            if hasattr(self.nvda_object, 'value'):
                self.nvda_object.value = text
                return True
        except:
            pass
        return False
        
    def get_text(self):
        """Obtient le texte de l'élément."""
        return self.value or self.name or self.description

class ManusUIModel:
    """Modèle de l'interface Manus."""
    
    def __init__(self):
        self.elements: List[ManusUIElement] = []
        self.last_scan = 0
        self.is_manus_active = False
        self.current_context = "unknown"  # "web", "desktop", "extension"
        
    def add_element(self, element: ManusUIElement):
        """Ajoute un élément au modèle."""
        # Éviter les doublons
        for existing in self.elements:
            if (existing.nvda_object == element.nvda_object or 
                (existing.function == element.function and existing.element_type == element.element_type)):
                # Mettre à jour l'élément existant
                existing.last_updated = time.time()
                return existing
        
        self.elements.append(element)
        return element
        
    def remove_stale_elements(self, max_age: float = 30.0):
        """Supprime les éléments obsolètes."""
        current_time = time.time()
        self.elements = [e for e in self.elements if current_time - e.last_updated < max_age]
        
    def get_elements_by_type(self, element_type: str) -> List[ManusUIElement]:
        """Obtient les éléments d'un type donné."""
        return [e for e in self.elements if e.element_type == element_type]
        
    def get_elements_by_function(self, function: str) -> List[ManusUIElement]:
        """Obtient les éléments d'une fonction donnée."""
        return [e for e in self.elements if e.function == function]
        
    def get_send_button(self) -> Optional[ManusUIElement]:
        """Obtient le bouton d'envoi principal."""
        send_buttons = self.get_elements_by_function("send")
        return send_buttons[0] if send_buttons else None
        
    def get_text_input(self) -> Optional[ManusUIElement]:
        """Obtient le champ de saisie principal."""
        text_fields = self.get_elements_by_function("main_input")
        return text_fields[0] if text_fields else None

class ManusUIDetector:
    """Détecteur d'éléments de l'interface Manus."""
    
    def __init__(self):
        self.ui_model = ManusUIModel()
        self.rules_engine = ManusRulesEngine()
        self.enabled = False
        self.scan_thread = None
        self.stop_scanning = False
        
    def enable(self):
        """Active la détection d'interface."""
        self.enabled = True
        self.stop_scanning = False
        self.scan_thread = threading.Thread(target=self._scan_loop, daemon=True)
        self.scan_thread.start()
        
    def disable(self):
        """Désactive la détection d'interface."""
        self.enabled = False
        self.stop_scanning = True
        if self.scan_thread:
            self.scan_thread.join(timeout=1)
            
    def _scan_loop(self):
        """Boucle de scan en arrière-plan."""
        while not self.stop_scanning:
            try:
                if self._is_manus_context():
                    self._scan_interface()
                time.sleep(2)  # Scan toutes les 2 secondes
            except Exception as e:
                print(f"Erreur dans le scan UI: {e}")
                time.sleep(5)
                
    def _is_manus_context(self) -> bool:
        """Vérifie si nous sommes dans un contexte Manus."""
        try:
            focus_obj = api.getFocusObject()
            if not focus_obj:
                return False
                
            # Vérifier l'application
            app = focus_obj.appModule
            if app and hasattr(app, 'appName'):
                app_name = app.appName.lower()
                if 'manus' in app_name:
                    self.ui_model.current_context = "desktop"
                    return True
                    
            # Vérifier les navigateurs web
            if app_name in ['chrome', 'firefox', 'msedge', 'iexplore']:
                # Vérifier l'URL ou le titre
                window_text = winUser.getWindowText(focus_obj.windowHandle)
                if window_text and ('manus' in window_text.lower() or 'manus.im' in window_text.lower()):
                    self.ui_model.current_context = "web"
                    return True
                    
            return False
        except Exception as e:
            print(f"Erreur dans _is_manus_context: {e}")
            return False
            
    def _scan_interface(self):
        """Scanne l'interface actuelle pour détecter les éléments Manus."""
        try:
            focus_obj = api.getFocusObject()
            if not focus_obj:
                return
                
            # Obtenir l'objet racine de l'application
            root_obj = focus_obj
            while root_obj.parent:
                root_obj = root_obj.parent
                
            # Scanner récursivement tous les objets
            self._scan_object_tree(root_obj)
            
            # Nettoyer les éléments obsolètes
            self.ui_model.remove_stale_elements()
            
            self.ui_model.last_scan = time.time()
            
        except Exception as e:
            print(f"Erreur dans _scan_interface: {e}")
            
    def _scan_object_tree(self, obj, max_depth: int = 10):
        """Scanne récursivement l'arbre d'objets."""
        if max_depth <= 0:
            return
            
        try:
            # Analyser l'objet actuel
            element = self.rules_engine.analyze_object(obj)
            if element:
                self.ui_model.add_element(element)
                
            # Scanner les enfants
            try:
                child = obj.firstChild
                while child:
                    self._scan_object_tree(child, max_depth - 1)
                    child = child.next
            except:
                pass
                
        except Exception as e:
            print(f"Erreur dans _scan_object_tree: {e}")

class ManusRulesEngine:
    """Moteur de règles pour identifier les éléments Manus."""
    
    def __init__(self):
        self.rules = self._load_rules()
        
    def _load_rules(self) -> List[Dict]:
        """Charge les règles de détection."""
        return [
            # Bouton d'envoi
            {
                'conditions': [
                    {'property': 'role', 'value': controlTypes.Role.BUTTON},
                    {'property': 'name', 'contains': ['envoyer', 'send', 'submit', '→']},
                ],
                'element_type': 'button',
                'function': 'send',
                'priority': 10
            },
            
            # Champ de saisie principal
            {
                'conditions': [
                    {'property': 'role', 'value': controlTypes.Role.EDITABLETEXT},
                    {'property': 'name', 'contains': ['message', 'texte', 'saisie', 'input', 'prompt']},
                ],
                'element_type': 'textfield',
                'function': 'main_input',
                'priority': 10
            },
            
            # Nouveau chat
            {
                'conditions': [
                    {'property': 'role', 'value': controlTypes.Role.BUTTON},
                    {'property': 'name', 'contains': ['nouveau', 'new', 'chat', 'conversation']},
                ],
                'element_type': 'button',
                'function': 'new_chat',
                'priority': 8
            },
            
            # Paramètres
            {
                'conditions': [
                    {'property': 'role', 'value': controlTypes.Role.BUTTON},
                    {'property': 'name', 'contains': ['paramètres', 'settings', 'config', '⚙']},
                ],
                'element_type': 'button',
                'function': 'settings',
                'priority': 7
            },
            
            # Historique
            {
                'conditions': [
                    {'property': 'role', 'value': controlTypes.Role.BUTTON},
                    {'property': 'name', 'contains': ['historique', 'history', 'conversations']},
                ],
                'element_type': 'button',
                'function': 'history',
                'priority': 7
            },
            
            # Upload de fichier
            {
                'conditions': [
                    {'property': 'role', 'value': controlTypes.Role.BUTTON},
                    {'property': 'name', 'contains': ['fichier', 'file', 'upload', 'télécharger', '📎']},
                ],
                'element_type': 'button',
                'function': 'file_upload',
                'priority': 6
            },
        ]
        
    def analyze_object(self, obj) -> Optional[ManusUIElement]:
        """Analyse un objet NVDA et retourne un ManusUIElement si pertinent."""
        try:
            for rule in sorted(self.rules, key=lambda r: r.get('priority', 0), reverse=True):
                if self._match_rule(obj, rule):
                    return ManusUIElement(
                        obj,
                        rule['element_type'],
                        rule['function'],
                        {'rule_priority': rule.get('priority', 0)}
                    )
            return None
        except Exception as e:
            print(f"Erreur dans analyze_object: {e}")
            return None
            
    def _match_rule(self, obj, rule: Dict) -> bool:
        """Vérifie si un objet correspond à une règle."""
        try:
            conditions = rule.get('conditions', [])
            for condition in conditions:
                if not self._match_condition(obj, condition):
                    return False
            return True
        except Exception as e:
            print(f"Erreur dans _match_rule: {e}")
            return False
            
    def _match_condition(self, obj, condition: Dict) -> bool:
        """Vérifie si un objet correspond à une condition."""
        try:
            property_name = condition['property']
            
            if property_name == 'role':
                return getattr(obj, 'role', None) == condition['value']
                
            elif property_name == 'name':
                obj_name = getattr(obj, 'name', '') or ''
                if 'contains' in condition:
                    return any(keyword.lower() in obj_name.lower() 
                             for keyword in condition['contains'])
                elif 'equals' in condition:
                    return obj_name.lower() == condition['equals'].lower()
                    
            elif property_name == 'description':
                obj_desc = getattr(obj, 'description', '') or ''
                if 'contains' in condition:
                    return any(keyword.lower() in obj_desc.lower() 
                             for keyword in condition['contains'])
                             
            return False
        except Exception as e:
            print(f"Erreur dans _match_condition: {e}")
            return False
