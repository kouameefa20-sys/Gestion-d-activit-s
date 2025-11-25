# smartface_conversation.py - Version IA Conversationnelle
print("🚀 SMARTFACE IMERTEL - MODE CONVERSATIONNEL")

import win32com.client
import time
import random
from database import DatabaseManager

class SmartFaceConversation:
    def __init__(self):
        print("🔧 Initialisation de l'IA SmartFace...")
        self.speaker = win32com.client.Dispatch("SAPI.SpVoice")
        self.db = DatabaseManager()
        self.setup_voice()
        self.conversation_history = []
        print("✅ IA SmartFace prête pour la conversation !")
        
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
            # Parler par phrases pour un débit naturel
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
        
        # Ajouter à l'historique
        if user_input:
            self.conversation_history.append(f"Utilisateur: {user_input}")
            
        return user_input
    
    def welcome(self):
        """Message de bienvenue conversationnel"""
        self.speak("Bonjour ! Je suis SmartFace, votre assistant intelligent de l'IMERTEL.")
        time.sleep(0.5)
        self.speak("Je suis là pour vous accompagner et répondre à toutes vos questions sur notre école.")
        time.sleep(0.5)
        self.speak("N'hésitez pas à me parler naturellement, je vous comprends !")
    
    def generate_conversational_response(self, question, db_response):
        """Générer une réponse conversationnelle"""
        question_lower = question.lower()
        
        # Salutations
        if any(word in question_lower for word in ['bonjour', 'salut', 'hello', 'coucou']):
            return random.choice([
                "Bonjour ! Ravie de vous rencontrer. Comment puis-je vous aider aujourd'hui ?",
                "Salut ! Je suis là pour vous orienter. Quelle est votre question ?",
                "Bonjour ! Je suis prête à répondre à toutes vos interrogations sur l'IMERTEL."
            ])
        
        # Remerciements
        elif any(word in question_lower for word in ['merci', 'remercie']):
            return random.choice([
                "Je vous en prie ! C'est un plaisir de vous aider.",
                "Avec grand plaisir ! N'hésitez pas si vous avez d'autres questions.",
                "De rien ! Bon courage pour votre projet à l'IMERTEL."
            ])
        
        # Si on a une réponse de la BD, la rendre conversationnelle
        if db_response:
            # Personnaliser selon le contexte
            if 'ime' in question_lower:
                intro = random.choice([
                    "Pour la spécialité IME, ",
                    "Concernant l'IME, ",
                    "En ce qui concerne l'Ingénierie Mécatronique, "
                ])
                return intro + db_response.lower()
            
            elif 'irst' in question_lower:
                intro = random.choice([
                    "Pour la spécialité IRST, ",
                    "En ce qui concerne les Réseaux et Télécommunications, ",
                    "Pour l'IRST, "
                ])
                return intro + db_response.lower()
            
            elif any(word in question_lower for word in ['frais', 'prix', 'cout', 'combien']):
                intro = random.choice([
                    "Au niveau des frais de scolarité, ",
                    "Pour les aspects financiers, ",
                    "Concernant les coûts de formation, "
                ])
                return intro + db_response.lower()
            
            elif any(word in question_lower for word in ['admission', 'inscription']):
                intro = random.choice([
                    "Pour l'admission, ",
                    "Concernant les conditions d'entrée, ",
                    "Pour s'inscrire, "
                ])
                return intro + db_response.lower()
            
            else:
                return db_response
        
        # Questions non comprises
        else:
            return random.choice([
                "Je ne suis pas sûre de comprendre. Pouvez-vous reformuler votre question ?",
                "Pouvez-vous préciser votre demande ? Je peux vous parler des formations, des frais, ou de l'admission.",
                "Je n'ai pas saisi. Souhaitez-vous des informations sur les spécialités, les coûts, ou autre chose ?"
            ])
    
    def process_conversation(self, question):
        """Traiter la conversation de façon intelligente"""
        print(f"🧠 Traitement: '{question}'")
        
        # Chercher dans la base de données
        db_response = self.db.search_answer(question)
        
        # Générer une réponse conversationnelle
        response = self.generate_conversational_response(question, db_response)
        
        # Ajouter à l'historique
        self.conversation_history.append(f"SmartFace: {response}")
        
        return response
    
    def show_conversation_help(self):
        """Aide conversationnelle"""
        help_text = """
💡 **CONVERSATION NATURELLE AVEC SMARTFACE**

Parlez-moi naturellement comme à un assistant :

• "Bonjour, je voudrais des infos sur l'IME"
• "Combien coûte la licence 1 ?"
• "Quelles sont les conditions pour le master ?" 
• "Peux-tu me parler des spécialités ?"
• "Comment vous contacter ?"
• "Merci pour ton aide !"

Je comprends le langage naturel ! 🎯
"""
        print(help_text)

# PROGRAMME PRINCIPAL
def main():
    try:
        print("="*70)
        print("🧠 SMARTFACE IMERTEL - MODE CONVERSATIONNEL")
        print("💬 Parlez naturellement, je vous comprends !")
        print("="*70)
        
        # Créer l'IA conversationnelle
        assistant = SmartFaceConversation()
        
        # Aide conversationnelle
        assistant.show_conversation_help()
        
        # Message de bienvenue
        assistant.welcome()
        
        # Boucle de conversation naturelle
        conversation_count = 0
        
        while True:
            conversation_count += 1
            print(f"\n💭 Conversation #{conversation_count}")
            
            # Écouter l'utilisateur
            question = assistant.listen()
            
            if not question:
                assistant.speak("Je n'ai pas entendu, pouvez-vous répéter ?")
                continue
            
            # Commandes spéciales
            if question.lower() in ['aide', 'help']:
                assistant.show_conversation_help()
                continue
            
            if question.lower() in ['au revoir', 'bye', 'quit', 'exit', 'à bientôt']:
                assistant.speak(random.choice([
                    "Au revoir ! Ce fut un plaisir de discuter avec vous.",
                    "À bientôt ! Bonne continuation dans vos projets.",
                    "Au revoir ! N'hésitez pas à revenir si vous avez d'autres questions."
                ]))
                break
            
            # Traiter la conversation
            response = assistant.process_conversation(question)
            
            # Répondre naturellement
            assistant.speak(response)
            
    except KeyboardInterrupt:
        print("\n🛑 Conversation interrompue")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
    finally:
        assistant.db.close()
        print("\n📝 Historique de la conversation:")
        for line in assistant.conversation_history[-5:]:  # Dernières 5 lignes
            print(f"  {line}")
        print("👋 Conversation terminée")

if __name__ == "__main__":
    main()