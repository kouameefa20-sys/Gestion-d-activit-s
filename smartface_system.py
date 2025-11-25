# smartface_system.py - Version WIN32COMPROUVÉE
print("🚀 SYSTÈME SMARTFACE - DÉMARRAGE...")

import win32com.client
import time
import random

class SmartFace:
    def __init__(self):
        print("🔧 Initialisation de SmartFace...")
        self.speaker = win32com.client.Dispatch("SAPI.SpVoice")
        self.setup_voice()
        print("✅ SmartFace prêt !")
        
    def setup_voice(self):
        """Configurer la voix"""
        try:
            # Obtenir les voix disponibles
            voices = self.speaker.GetVoices()
            print(f"🎙️ Nombre de voix disponibles: {voices.Count}")
            
            # Essayer de trouver une voix française
            for i in range(voices.Count):
                voice = voices.Item(i)
                print(f"  Voix {i}: {voice.GetDescription()}")
                if "French" in voice.GetDescription() or "Français" in voice.GetDescription():
                    self.speaker.Voice = voice
                    print(f"✅ Voix française sélectionnée: {voice.GetDescription()}")
                    break
            else:
                # Utiliser la voix par défaut
                print("ℹ️ Utilisation de la voix par défaut")
                
        except Exception as e:
            print(f"⚠️ Configuration voix: {e}")
    
    def speak(self, text):
        """Faire parler SmartFace - Version fiable"""
        print(f"🤖 SMARTFACE: {text}")
        try:
            self.speaker.Speak(text)
            # Petite pause naturelle après avoir parlé
            time.sleep(0.8)
        except Exception as e:
            print(f"❌ Erreur vocale: {e}")
    
    def listen(self):
        """Écouter via entrée texte"""
        print("\n" + "="*50)
        print("🎤 [SMARTFACE VOUS ÉCOUTE - Tapez votre question]")
        user_input = input("👤 VOUS: ").strip()
        return user_input
    
    def welcome(self):
        """Message de bienvenue animé"""
        self.speak("Bonjour !")
        time.sleep(0.5)
        self.speak("Je suis SmartFace, votre assistant interactif.")
        time.sleep(0.5)
        self.speak("Je peux vous renseigner sur notre école.")
        time.sleep(0.3)
        self.speak("N'hésitez pas à me poser vos questions !")
    
    def process_question(self, question):
        """Traiter la question et donner une réponse"""
        question_lower = question.lower()
        
        # Base de connaissances améliorée
        if any(word in question_lower for word in ['bonjour', 'salut', 'hello', 'coucou']):
            return random.choice([
                "Bonjour ! Ravie de vous rencontrer. Comment puis-je vous aider ?",
                "Salut ! Je suis là pour vous orienter. Quelle est votre question ?",
                "Bonjour ! Posez-moi toutes vos questions sur notre établissement."
            ])
        
        elif any(word in question_lower for word in ['filière', 'formation', 'étude', 'cursus', 'programme']):
            return "Nous proposons plusieurs filières : Licence en Informatique, Master en Réseaux et Télécommunications, et une formation en Génie Logiciel. La durée des études est de 3 ans pour la licence et 2 ans pour le master."
        
        elif any(word in question_lower for word in ['horaire', 'heure', 'cours', 'emploi du temps']):
            return "Les cours se déroulent du lundi au vendredi, de 8 heures à 18 heures. La pause déjeuner est de 12h à 14h. Les vendredis après-midi sont souvent consacrés aux travaux pratiques."
        
        elif any(word in question_lower for word in ['responsable', 'directeur', 'professeur', 'enseignant']):
            return "Le directeur de l'école est Professeur Diallo. Le responsable du département informatique est Docteur Koffi Aka. Vous pouvez les rencontrer sur rendez-vous."
        
        elif any(word in question_lower for word in ['inscription', 'admission', 's\'inscrire', 'dossier']):
            return "Pour vous inscrire, vous devez fournir : votre baccalauréat, une pièce d'identité, 4 photos d'identité, et remplir le formulaire d'admission. Les inscriptions sont ouvertes de juin à septembre."
        
        elif any(word in question_lower for word in ['prix', 'frais', 'coût', 'scolarité', 'tarif']):
            return "Les frais de scolarité sont de 150,000 FCFA par an pour la licence et 200,000 FCFA pour le master. Des facilités de paiement sont possibles."
        
        elif any(word in question_lower for word in ['bibliothèque', 'livre', 'documentation']):
            return "La bibliothèque est ouverte du lundi au vendredi de 8h à 20h, et le samedi de 9h à 13h. Elle contient plus de 10,000 ouvrages spécialisés."
        
        elif any(word in question_lower for word in ['stage', 'entreprise', 'professionnel']):
            return "Un stage de 3 mois est obligatoire en fin de deuxième année. Notre service de carrière vous aide à trouver des entreprises partenaires."
        
        elif any(word in question_lower for word in ['merci', 'remerciement']):
            return random.choice([
                "Je vous en prie ! N'hésitez pas si vous avez d'autres questions.",
                "Avec plaisir ! Je suis là pour vous aider.",
                "De rien ! N'hésitez pas à revenir vers moi."
            ])
        
        elif any(word in question_lower for word in ['au revoir', 'bye', 'quit', 'exit', 'à bientôt']):
            return "exit"
        
        else:
            return "Je n'ai pas bien compris votre question. Je peux vous parler des filières, des horaires, des inscriptions, des frais de scolarité, ou des responsables. Pouvez-vous reformuler ?"

# PROGRAMME PRINCIPAL
def main():
    try:
        print("="*60)
        print("🤖 SMARTFACE - Assistant Interactif d'Information")
        print("="*60)
        
        # Créer l'assistant SmartFace
        assistant = SmartFace()
        
        # Message de bienvenue
        assistant.welcome()
        
        # Boucle de conversation
        conversation_count = 0
        while True:
            conversation_count += 1
            print(f"\n💬 Conversation #{conversation_count}")
            
            # Écouter la question
            question = assistant.listen()
            
            if not question:
                assistant.speak("Je n'ai pas saisi votre question. Pouvez-vous répéter ?")
                continue
            
            # Traiter la question
            response = assistant.process_question(question)
            
            # Vérifier si c'est une demande de sortie
            if response == "exit":
                assistant.speak("Au revoir ! Passez une excellente journée et à bientôt !")
                print("\n👋 SmartFace se ferme... Merci de votre visite !")
                break
            
            # Donner la réponse
            assistant.speak(response)
            
    except KeyboardInterrupt:
        print("\n\n🛑 Programme interrompu")
        assistant.speak("Au revoir !")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")

if __name__ == "__main__":
    main()