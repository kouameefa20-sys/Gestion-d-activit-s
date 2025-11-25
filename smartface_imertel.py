# smartface_imertel.py - SMARTFACE IMERTEL IA COMPLÈTE
print("🚀 SMARTFACE IMERTEL - ASSISTANT INTELLIGENT")

import win32com.client
import time
import random
from database import DatabaseManager

class SmartFaceIMERTEL:
    def __init__(self):
        print("🔧 Initialisation de l'IA SmartFace...")
        self.speaker = win32com.client.Dispatch("SAPI.SpVoice")
        self.db = DatabaseManager()
        self.setup_voice()
        
        # MÉMOIRE DE CONVERSATION
        self.conversation_context = {
            'last_topic': None,
            'last_question': None,
            'last_specialite': None,
            'last_niveau': None,
            'last_domaine': None
        }
        
        print("✅ IA SmartFace prête !")
        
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
        """Analyser le contexte de la question"""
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
        """Mettre à jour le contexte de conversation"""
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
        if any(word in question_lower for word in ['bonjour', 'salut', 'hello']):
            return random.choice([
                "Bonjour ! Je suis SmartFace, ravie de vous aider aujourd'hui.",
                "Salut ! Comment puis-je vous accompagner pour vos questions sur l'IMERTEL ?",
                "Bonjour ! Je suis là pour vous orienter dans vos choix de formation."
            ])
        
        # Remerciements
        elif any(word in question_lower for word in ['merci', 'remercie']):
            return random.choice([
                "Je vous en prie ! N'hésitez pas si vous avez d'autres questions.",
                "Avec plaisir ! Bonne continuation dans vos recherches.",
                "De rien ! C'est un vrai bonheur de pouvoir vous aider."
            ])
        
        # Au revoir
        elif any(word in question_lower for word in ['au revoir', 'bye', 'quit', 'exit']):
            return "exit"
        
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
    
    def process_conversation(self, question):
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
        self.speak("Je suis là pour vous guider dans toutes vos questions sur nos formations IME et IRST.")
    
    def show_help(self):
        """Afficher l'aide conversationnelle"""
        help_text = """
💡 **CONVERSATION INTELLIGENTE AVEC SMARTFACE**

Parlez-moi naturellement, je comprends le contexte :

• "Bonjour, je veux des infos sur l'admission"
• "Combien coûte la licence 1 ?"
• "Et pour le master ?"  ← Je me souviens du contexte !
• "Parle-moi de l'IME"
• "Quels sont les contacts ?"
• "Merci pour ton aide !"

Je suis une IA qui comprend vos besoins ! 🎯
"""
        print(help_text)

# PROGRAMME PRINCIPAL
def main():
    try:
        print("="*70)
        print("🧠 SMARTFACE IMERTEL - ASSISTANT INTELLIGENT")
        print("🎓 IME - IRST - Votre guide personnalisé")
        print("💬 Je comprends le contexte de nos conversations !")
        print("="*70)
        
        # Créer l'IA SmartFace
        assistant = SmartFaceIMERTEL()
        
        # Aide conversationnelle
        assistant.show_help()
        
        # Message de bienvenue
        assistant.welcome()
        
        # Boucle de conversation intelligente
        conversation_count = 0
        
        while True:
            conversation_count += 1
            print(f"\n💭 Conversation #{conversation_count}")
            print(f"📊 Contexte: {assistant.conversation_context['last_topic']} - {assistant.conversation_context['last_niveau']}")
            
            # Écouter l'utilisateur
            question = assistant.listen()
            
            if not question:
                assistant.speak("Je n'ai pas entendu, pouvez-vous répéter ?")
                continue
            
            # Commandes spéciales
            if question.lower() in ['aide', 'help']:
                assistant.show_help()
                continue
            
            # Traiter la conversation
            response = assistant.process_conversation(question)
            
            # Vérifier l'arrêt
            if response == "exit":
                assistant.speak(random.choice([
                    "Au revoir ! Ce fut un plaisir de discuter avec vous.",
                    "À bientôt ! Bonne continuation dans vos projets.",
                    "Au revoir ! N'hésitez pas à revenir si vous avez d'autres questions."
                ]))
                break
            
            # Répondre
            assistant.speak(response)
            
    except KeyboardInterrupt:
        print("\n🛑 Conversation interrompue")
        assistant.speak("Au revoir !")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
    finally:
        # Fermer la base de données
        assistant.db.close()
        print("\n👋 SmartFace IMERTEL fermé - Merci !")

if __name__ == "__main__":
    main()