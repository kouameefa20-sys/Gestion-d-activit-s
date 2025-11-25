# smartface_ia_context.py - Version avec Mémoire Contextuelle CORRIGÉE
print("🚀 SMARTFACE IMERTEL - IA AVEC MÉMOIRE CONTEXTUELLE")

import win32com.client
import time
import random
from database import DatabaseManager

class SmartFaceIA:
    def __init__(self):
        print("🔧 Initialisation de l'IA contextuelle...")
        self.speaker = win32com.client.Dispatch("SAPI.SpVoice")
        self.db = DatabaseManager()
        self.setup_voice()
        
        # MÉMOIRE DE CONVERSATION AMÉLIORÉE
        self.conversation_context = {
            'last_topic': None,
            'last_question': None,
            'last_specialite': None,
            'last_niveau': None,
            'last_domaine': None
        }
        
        print("✅ IA contextuelle prête !")
        
    def setup_voice(self):
        """Configurer la voix naturelle"""
        try:
            voices = self.speaker.GetVoices()
            for i in range(voices.Count):
                voice = voices.Item(i)
                if "French" in voice.GetDescription() or "Français" in voice.GetDescription():
                    self.speaker.Voice = voice
                    break
        except Exception as e:
            print(f"⚠️ Configuration voix: {e}")
    
    def speak(self, text, delay=0.3):
        """Parler de façon naturelle"""
        print(f"🤖 SMARTFACE: {text}")
        try:
            sentences = text.split('. ')
            for sentence in sentences:
                if sentence.strip():
                    self.speaker.Speak(sentence.strip())
                    time.sleep(delay)
        except Exception as e:
            print(f"❌ Erreur vocale: {e}")
    
    def listen(self):
        """Écouter l'utilisateur"""
        print("\n" + "="*50)
        print("💬 [À vous de parler...]")
        user_input = input("👤 VOUS: ").strip()
        return user_input
    
    def analyze_context(self, question):
        """Analyser le contexte de la question - VERSION CORRIGÉE"""
        question_lower = question.lower()
        
        # Détecter les références contextuelles
        context_question = question_lower
        
        # Si question courte, utiliser le contexte précédent
        if len(question.split()) <= 4 and self.conversation_context['last_topic']:
            if any(word in question_lower for word in ['et', 'puis', 'aussi', 'quel', 'quelle', 'pour', 'pour le', 'pour la', 'et pour']):
                
                # CONTEXTE ADMISSION
                if self.conversation_context['last_topic'] == 'admission':
                    if 'master' in question_lower:
                        context_question = 'admission master'
                    elif 'licence 1' in question_lower or '1' in question_lower:
                        context_question = 'admission licence 1'
                    elif 'licence 2' in question_lower or '2' in question_lower:
                        context_question = 'admission licence 2'
                    elif 'licence 3' in question_lower or '3' in question_lower:
                        context_question = 'admission licence 3'
                    else:
                        context_question = 'admission'
                
                # CONTEXTE FRAIS
                elif self.conversation_context['last_topic'] == 'frais':
                    if 'master' in question_lower:
                        context_question = 'frais master'
                    elif 'licence 1' in question_lower or '1' in question_lower:
                        context_question = 'frais licence 1'
                    elif 'licence 2' in question_lower or '2' in question_lower:
                        context_question = 'frais licence 2'
                    elif 'licence 3' in question_lower or '3' in question_lower:
                        context_question = 'frais licence 3'
                    else:
                        context_question = 'frais'
                
                # CONTEXTE SPÉCIALITÉ
                elif self.conversation_context['last_topic'] == 'specialite':
                    if 'ime' in question_lower:
                        context_question = 'ime'
                    elif 'irst' in question_lower:
                        context_question = 'irst'
                    else:
                        context_question = 'specialites'
        
        print(f"🔍 Question contextuelle: '{context_question}'")
        return context_question
    
    def update_context(self, question, response):
        """Mettre à jour le contexte de conversation - VERSION CORRIGÉE"""
        question_lower = question.lower()
        
        # Détecter le sujet actuel
        if any(word in question_lower for word in ['admission', 'condition', 'inscription', 'admis']):
            self.conversation_context['last_topic'] = 'admission'
            self.conversation_context['last_domaine'] = 'admission'
            
        elif any(word in question_lower for word in ['frais', 'prix', 'cout', 'combien']):
            self.conversation_context['last_topic'] = 'frais'
            self.conversation_context['last_domaine'] = 'frais'
            
        elif any(word in question_lower for word in ['ime', 'mecatronique']):
            self.conversation_context['last_topic'] = 'specialite'
            self.conversation_context['last_specialite'] = 'ime'
            self.conversation_context['last_domaine'] = 'formations'
            
        elif any(word in question_lower for word in ['irst', 'reseau', 'telecom']):
            self.conversation_context['last_topic'] = 'specialite'
            self.conversation_context['last_specialite'] = 'irst'
            self.conversation_context['last_domaine'] = 'formations'
        
        # Extraire le niveau si présent
        if 'licence 1' in question_lower or 'licence1' in question_lower:
            self.conversation_context['last_niveau'] = 'licence 1'
        elif 'licence 2' in question_lower or 'licence2' in question_lower:
            self.conversation_context['last_niveau'] = 'licence 2'
        elif 'licence 3' in question_lower or 'licence3' in question_lower:
            self.conversation_context['last_niveau'] = 'licence 3'
        elif 'master' in question_lower:
            self.conversation_context['last_niveau'] = 'master'
        
        self.conversation_context['last_question'] = question
        
        print(f"🧠 Contexte mis à jour: {self.conversation_context}")
    
    def generate_intelligent_response(self, question, db_response):
        """Générer une réponse intelligente et contextuelle"""
        question_lower = question.lower()
        
        # Salutations
        if any(word in question_lower for word in ['bonjour', 'salut']):
            return random.choice([
                "Bonjour ! Je suis SmartFace, ravie de vous aider aujourd'hui.",
                "Salut ! Comment puis-je vous accompagner pour vos questions sur l'IMERTEL ?",
                "Bonjour ! Je suis là pour vous orienter dans vos choix de formation."
            ])
        
        # Remerciements
        elif any(word in question_lower for word in ['merci']):
            return random.choice([
                "Je vous en prie ! N'hésitez pas si vous avez d'autres questions.",
                "Avec plaisir ! Bonne continuation dans vos recherches.",
                "De rien ! C'est un vrai bonheur de pouvoir vous aider."
            ])
        
        # Réponses contextuelles intelligentes
        if db_response:
            # Adapter le ton selon le contexte
            if self.conversation_context['last_topic'] == 'admission':
                if 'master' in question_lower:
                    return f"Pour l'admission en master, {db_response.lower()}"
                elif 'licence 1' in question_lower:
                    return f"Concernant la licence 1, {db_response.lower()}"
                elif 'licence 2' in question_lower:
                    return f"Pour la licence 2, {db_response.lower()}"
                elif 'licence 3' in question_lower:
                    return f"En ce qui concerne la licence 3, {db_response.lower()}"
                else:
                    return f"Voici les informations sur l'admission : {db_response.lower()}"
            
            elif self.conversation_context['last_topic'] == 'frais':
                if 'master' in question_lower:
                    return f"Pour les frais du master, {db_response.lower()}"
                elif 'licence 1' in question_lower:
                    return f"Concernant la licence 1, {db_response.lower()}"
                elif 'licence 2' in question_lower:
                    return f"Pour la licence 2, {db_response.lower()}"
                elif 'licence 3' in question_lower:
                    return f"En ce qui concerne la licence 3, {db_response.lower()}"
                else:
                    return f"Au niveau des frais, {db_response.lower()}"
            
            elif self.conversation_context['last_topic'] == 'specialite':
                if 'ime' in question_lower:
                    return f"La spécialité IME est passionnante ! {db_response.lower()}"
                elif 'irst' in question_lower:
                    return f"La spécialité IRST est très prometteuse ! {db_response.lower()}"
                else:
                    return f"Pour les spécialités, {db_response.lower()}"
            
            return db_response
        
        # Questions non comprises avec suggestions contextuelles
        else:
            if self.conversation_context['last_topic'] == 'admission':
                return "Je peux vous donner plus de détails sur l'admission. Pour quel niveau souhaitez-vous des informations : licence 1, 2, 3 ou master ?"
            elif self.conversation_context['last_topic'] == 'frais':
                return "Je peux vous préciser les frais. Pour quel niveau voulez-vous connaître les coûts : licence 1, 2, 3 ou master ?"
            elif self.conversation_context['last_topic'] == 'specialite':
                return "Souhaitez-vous plus d'informations sur l'IME ou l'IRST ?"
            else:
                return random.choice([
                    "Pouvez-vous préciser votre question ? Je peux vous parler des formations, des frais, ou de l'admission.",
                    "Je ne suis pas sûre de comprendre. Parlez-moi de ce qui vous intéresse !",
                    "Dites-moi ce que vous cherchez exactement, je serai ravie de vous aider."
                ])
    
    def process_intelligent_conversation(self, question):
        """Traiter la conversation de façon intelligente"""
        print(f"🧠 Analyse: '{question}'")
        
        # Analyser le contexte
        context_question = self.analyze_context(question)
        
        # Chercher dans la base de données
        db_response = self.db.search_answer(context_question)
        
        # Générer une réponse intelligente
        response = self.generate_intelligent_response(question, db_response)
        
        # Mettre à jour le contexte
        self.update_context(question, response)
        
        return response
    
    def welcome(self):
        """Message de bienvenue intelligent"""
        self.speak("Bonjour ! Je suis SmartFace, votre assistante intelligente de l'IMERTEL.")
        time.sleep(0.5)
        self.speak("Je comprends le contexte de nos conversations, alors n'hésitez pas à parler naturellement !")
        time.sleep(0.5)
        self.speak("Je suis là pour vous guider dans toutes vos questions sur notre école.")

# PROGRAMME PRINCIPAL
def main():
    try:
        print("="*70)
        print("🧠 SMARTFACE IMERTEL - IA INTELLIGENTE")
        print("💬 Je me souviens de notre conversation !")
        print("="*70)
        
        # Créer l'IA intelligente
        assistant = SmartFaceIA()
        
        # Message de bienvenue
        assistant.welcome()
        
        # Boucle de conversation intelligente
        while True:
            print(f"\n💭 [Contexte: {assistant.conversation_context['last_topic']} - {assistant.conversation_context['last_niveau']}]")
            
            # Écouter l'utilisateur
            question = assistant.listen()
            
            if not question:
                assistant.speak("Pourriez-vous répéter votre question ?")
                continue
            
            # Arrêt
            if question.lower() in ['au revoir', 'bye', 'quit', 'exit']:
                assistant.speak("Au revoir ! Ce fut un plaisir d'échanger avec vous.")
                break
            
            # Traiter la conversation intelligente
            response = assistant.process_intelligent_conversation(question)
            
            # Répondre
            assistant.speak(response)
            
    except KeyboardInterrupt:
        print("\n🛑 Conversation interrompue")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
    finally:
        assistant.db.close()
        print("👋 Conversation terminée")

if __name__ == "__main__":
    main()