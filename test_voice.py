# test_voice.py
print("🎯 Début du test SmartFace...")

import speech_recognition as sr
import pyttsx3
import time

# Initialisation
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    print(f"🤖 SmartFace: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("🎤 Écoute... Parle maintenant!")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5)
            print("🔄 Traitement...")
            text = recognizer.recognize_google(audio, language='fr-FR')
            print(f"👤 Vous: {text}")
            return text
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as e:
            print(f"Erreur: {e}")
            return ""

# Programme principal
if __name__ == "__main__":
    speak("Bonjour! Je suis SmartFace. Test vocal.")
    time.sleep(1)
    
    speak("Dis moi quelque chose...")
    user_text = listen()
    
    if user_text:
        speak(f"Super! Tu as dit: {user_text}")
        speak("Test réussi! On continue.")
    else:
        speak("Problème micro. Vérifie tes paramètres.")