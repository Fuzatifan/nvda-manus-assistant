import requests
import json
import os
import tempfile
import winsound # Windows-specific audio playback

class ManusAPIClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.manus.im/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def _make_request(self, endpoint, data):
        try:
            response = requests.post(f"{self.base_url}/{endpoint}", headers=self.headers, json=data)
            response.raise_for_status()  # Lève une exception pour les codes d'état HTTP d'erreur
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erreur lors de la requête API Manus: {e}")
            return None

    def text_to_speech(self, text, voice_id="default"): # voice_id est un placeholder, à adapter selon l'API Manus réelle
        data = {
            "text": text,
            "voice_id": voice_id,
            "response_type": "audio_url" # Demander une URL pour le fichier audio
        }
        response = self._make_request("tts", data)
        if response and "audio_url" in response:
            audio_url = response["audio_url"]
            try:
                audio_response = requests.get(audio_url, stream=True)
                audio_response.raise_for_status()
                # Sauvegarder le fichier audio dans un fichier temporaire
                temp_audio_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
                for chunk in audio_response.iter_content(chunk_size=8192):
                    temp_audio_file.write(chunk)
                temp_audio_file.close()
                return temp_audio_file.name
            except requests.exceptions.RequestException as e:
                print(f"Erreur lors du téléchargement du fichier audio: {e}")
                return None
        return None

    def get_assistance(self, prompt, context=None):
        data = {
            "prompt": prompt,
            "context": context
        }
        response = self._make_request("assistance", data)
        if response and "response_text" in response:
            return response["response_text"]
        return None

    def get_summary(self, text, max_length=None):
        """Obtient un résumé du texte fourni."""
        prompt = f"Résume ce texte en français en quelques phrases clés"
        if max_length:
            prompt += f" (maximum {max_length} mots)"
        prompt += f" :\n\n{text}"
        
        return self.get_assistance(prompt)

    def translate_text(self, text, target_language="français"):
        """Traduit le texte dans la langue cible."""
        prompt = f"Traduis ce texte en {target_language} :\n\n{text}"
        return self.get_assistance(prompt)

    def define_words(self, words):
        """Obtient les définitions des mots fournis."""
        if isinstance(words, list):
            words_str = ", ".join(words)
        else:
            words_str = words
        
        prompt = f"Définis brièvement ces mots ou acronymes en français : {words_str}"
        return self.get_assistance(prompt)

    def explain_error(self, error_text):
        """Explique un message d'erreur et propose des solutions."""
        prompt = f"Explique cette erreur en français et propose des solutions possibles :\n\n{error_text}"
        return self.get_assistance(prompt)

    def analyze_urls(self, text_with_urls):
        """Analyse et résume le contenu probable des URLs dans le texte."""
        prompt = f"Identifie et résume brièvement le contenu probable de ces liens :\n\n{text_with_urls}"
        return self.get_assistance(prompt)

    def play_audio_file(self, file_path):
        if os.path.exists(file_path):
            try:
                winsound.PlaySound(file_path, winsound.SND_FILENAME)
                os.remove(file_path) # Supprimer le fichier temporaire après lecture
            except Exception as e:
                print(f"Erreur lors de la lecture du fichier audio: {e}")
        else:
            print(f"Fichier audio non trouvé: {file_path}")
