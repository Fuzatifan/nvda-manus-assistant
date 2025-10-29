import wx
import gui
from config import conf

# Placeholder for gettext
def _(text):
    return text

class SettingsDialog(gui.SettingsDialog):

    title = _("Paramètres de Manus Assistant")

    def makeSettings(self, sizer):
        settingsSizer = wx.BoxSizer(wx.VERTICAL)

        # Clé API
        apiKeySizer = wx.BoxSizer(wx.HORIZONTAL)
        apiKeySizer.Add(wx.StaticText(self, label=_("Clé API Manus :")), flag=wx.ALIGN_CENTER_VERTICAL)
        self.apiKey = wx.TextCtrl(self, value=conf["manusAssistant"]["apiKey"])
        apiKeySizer.Add(self.apiKey, proportion=1, flag=wx.EXPAND)
        settingsSizer.Add(apiKeySizer, flag=wx.EXPAND | wx.ALL, border=5)

        # Section Réponses automatiques
        autoResponsesBox = wx.StaticBoxSizer(wx.VERTICAL, self, _("Réponses automatiques"))
        
        # Activer les réponses automatiques
        self.autoResponsesEnabled = wx.CheckBox(self, label=_("Activer les réponses automatiques"))
        self.autoResponsesEnabled.SetValue(conf["manusAssistant"]["autoResponsesEnabled"])
        autoResponsesBox.Add(self.autoResponsesEnabled, flag=wx.ALL, border=5)
        
        # Réponses audio
        self.audioResponses = wx.CheckBox(self, label=_("Lecture audio des réponses"))
        self.audioResponses.SetValue(conf["manusAssistant"]["audioResponses"])
        autoResponsesBox.Add(self.audioResponses, flag=wx.ALL, border=5)
        
        # Types de réponses automatiques
        typesBox = wx.StaticBoxSizer(wx.VERTICAL, self, _("Types de réponses automatiques"))
        
        self.resumeDocumentEnabled = wx.CheckBox(self, label=_("Résumé automatique de documents"))
        self.resumeDocumentEnabled.SetValue(conf["manusAssistant"]["resumeDocumentEnabled"])
        typesBox.Add(self.resumeDocumentEnabled, flag=wx.ALL, border=3)
        
        self.translateTextEnabled = wx.CheckBox(self, label=_("Traduction automatique"))
        self.translateTextEnabled.SetValue(conf["manusAssistant"]["translateTextEnabled"])
        typesBox.Add(self.translateTextEnabled, flag=wx.ALL, border=3)
        
        self.defineWordsEnabled = wx.CheckBox(self, label=_("Définition automatique de mots"))
        self.defineWordsEnabled.SetValue(conf["manusAssistant"]["defineWordsEnabled"])
        typesBox.Add(self.defineWordsEnabled, flag=wx.ALL, border=3)
        
        self.explainErrorEnabled = wx.CheckBox(self, label=_("Explication automatique d'erreurs"))
        self.explainErrorEnabled.SetValue(conf["manusAssistant"]["explainErrorEnabled"])
        typesBox.Add(self.explainErrorEnabled, flag=wx.ALL, border=3)
        
        self.summarizeUrlsEnabled = wx.CheckBox(self, label=_("Analyse automatique de liens"))
        self.summarizeUrlsEnabled.SetValue(conf["manusAssistant"]["summarizeUrlsEnabled"])
        typesBox.Add(self.summarizeUrlsEnabled, flag=wx.ALL, border=3)
        
        autoResponsesBox.Add(typesBox, flag=wx.EXPAND | wx.ALL, border=5)
        
        # Paramètres avancés
        advancedBox = wx.StaticBoxSizer(wx.VERTICAL, self, _("Paramètres avancés"))
        
        # Seuil de longueur pour résumé
        lengthSizer = wx.BoxSizer(wx.HORIZONTAL)
        lengthSizer.Add(wx.StaticText(self, label=_("Longueur minimale pour résumé (mots) :")), flag=wx.ALIGN_CENTER_VERTICAL)
        self.resumeThreshold = wx.SpinCtrl(self, value=str(conf["manusAssistant"]["resumeThreshold"]), min=100, max=5000)
        lengthSizer.Add(self.resumeThreshold, flag=wx.EXPAND)
        advancedBox.Add(lengthSizer, flag=wx.EXPAND | wx.ALL, border=3)
        
        autoResponsesBox.Add(advancedBox, flag=wx.EXPAND | wx.ALL, border=5)
        
        settingsSizer.Add(autoResponsesBox, flag=wx.EXPAND | wx.ALL, border=5)
        
        # NOUVELLE Section Reconnaissance d'interface
        uiDetectionBox = wx.StaticBoxSizer(wx.VERTICAL, self, _("Reconnaissance d'interface Manus"))
        
        # Activer la reconnaissance d'interface
        self.uiDetectionEnabled = wx.CheckBox(self, label=_("Activer la reconnaissance d'interface Manus"))
        self.uiDetectionEnabled.SetValue(conf["manusAssistant"]["uiDetectionEnabled"])
        uiDetectionBox.Add(self.uiDetectionEnabled, flag=wx.ALL, border=5)
        
        # Navigation automatique
        self.autoNavigationEnabled = wx.CheckBox(self, label=_("Activer la navigation automatique"))
        self.autoNavigationEnabled.SetValue(conf["manusAssistant"]["autoNavigationEnabled"])
        uiDetectionBox.Add(self.autoNavigationEnabled, flag=wx.ALL, border=5)
        
        # Informations sur les raccourcis
        infoText = wx.StaticText(self, label=_(
            "Raccourcis pour l'interface Manus :\n"
            "• NVDA+Shift+Entrée : Envoi rapide du texte sélectionné\n"
            "• NVDA+Ctrl+N : Nouvelle conversation\n"
            "• NVDA+Ctrl+Shift+S : Ouvrir paramètres Manus\n"
            "• NVDA+Ctrl+H : Ouvrir historique\n"
            "• NVDA+Ctrl+Flèches : Navigation entre éléments\n"
            "• NVDA+Ctrl+I : Statut de l'interface"
        ))
        uiDetectionBox.Add(infoText, flag=wx.ALL, border=5)
        
        settingsSizer.Add(uiDetectionBox, flag=wx.EXPAND | wx.ALL, border=5)
        
        sizer.Add(settingsSizer, proportion=1, flag=wx.EXPAND)

    def onOk(self, event):
        # Sauvegarder tous les paramètres
        conf["manusAssistant"]["apiKey"] = self.apiKey.GetValue()
        conf["manusAssistant"]["autoResponsesEnabled"] = self.autoResponsesEnabled.GetValue()
        conf["manusAssistant"]["audioResponses"] = self.audioResponses.GetValue()
        conf["manusAssistant"]["resumeDocumentEnabled"] = self.resumeDocumentEnabled.GetValue()
        conf["manusAssistant"]["translateTextEnabled"] = self.translateTextEnabled.GetValue()
        conf["manusAssistant"]["defineWordsEnabled"] = self.defineWordsEnabled.GetValue()
        conf["manusAssistant"]["explainErrorEnabled"] = self.explainErrorEnabled.GetValue()
        conf["manusAssistant"]["summarizeUrlsEnabled"] = self.summarizeUrlsEnabled.GetValue()
        conf["manusAssistant"]["resumeThreshold"] = self.resumeThreshold.GetValue()
        
        # Nouveaux paramètres de reconnaissance d'interface
        conf["manusAssistant"]["uiDetectionEnabled"] = self.uiDetectionEnabled.GetValue()
        conf["manusAssistant"]["autoNavigationEnabled"] = self.autoNavigationEnabled.GetValue()
        
        super().onOk(event)
