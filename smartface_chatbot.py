# smartface_background.py - Recherche en arrière-plan
import threading
import time
import requests
from bs4 import BeautifulSoup
import random

class SmartFaceBackground:
    def __init__(self):
        self.recherche_en_cours = False
        self.dernieres_decouvertes = []
        print("🔍 SmartFace Recherche Active activé...")
        
    def rechercher_en_arriere_plan(self, question_actuelle):
        """Lancer des recherches parallèles"""
        if self.recherche_en_cours:
            return
            
        self.recherche_en_cours = True
        
        def recherche_parallele():
            print(f"\n🔄 [Background] Je cherche d'autres infos liées à '{question_actuelle}'...")
            
            # Recherches parallèles basées sur la question actuelle
            recherches = self.generer_recherches_paralleles(question_actuelle)
            
            for recherche in recherches:
                time.sleep(random.uniform(2, 4))  # Simulation recherche
                decouverte = self.faire_recherche_specifique(recherche)
                if decouverte:
                    self.dernieres_decouvertes.append(decouverte)
                    print(f"💡 [Background] Découverte: {decouverte}")
            
            self.recherche_en_cours = False
            print("✅ [Background] Recherches parallèles terminées")
        
        # Lancer dans un thread séparé
        thread = threading.Thread(target=recherche_parallele)
        thread.daemon = True
        thread.start()
    
    def generer_recherches_paralleles(self, question):
        """Générer des recherches liées"""
        recherches = []
        
        if 'encadrant' in question.lower() or 'professeur' in question.lower():
            recherches = [
                "équipe pédagogique IMERTEL",
                "enseignants chercheurs IMERTEL",
                "encadrement technique IMERTEL",
                "responsables de département IMERTEL"
            ]
        elif 'frais' in question.lower() or 'prix' in question.lower():
            recherches = [
                "bourses IMERTEL",
                "facilités de paiement IMERTEL", 
                "frais formation en ligne IMERTEL",
                "coût total formation IMERTEL"
            ]
        elif 'admission' in question.lower():
            recherches = [
                "calendrier admission IMERTEL",
                "dossier admission IMERTEL",
                "concours entrée IMERTEL",
                "procédure inscription IMERTEL"
            ]
        elif 'ime' in question.lower():
            recherches = [
                "débouchés IME IMERTEL",
                "programme cours IME",
                "laboratoires IME",
                "projets IME IMERTEL"
            ]
        elif 'irst' in question.lower():
            recherches = [
                "débouchés IRST IMERTEL", 
                "programme cours IRST",
                "partenariats IRST",
                "projets IRST IMERTEL"
            ]
        else:
            # Recherches générales
            recherches = [
                "actualités IMERTEL",
                "événements IMERTEL",
                "partenariats IMERTEL",
                "projets recherche IMERTEL"
            ]
        
        return recherches
    
    def faire_recherche_specifique(self, terme_recherche):
        """Faire une recherche spécifique"""
        try:
            # Simulation de recherches variées
            decouvertes = {
                "équipe pédagogique IMERTEL": "L'équipe comprend des docteurs et ingénieurs expérimentés",
                "bourses IMERTEL": "Des bourses sont disponibles pour les meilleurs dossiers",
                "calendrier admission IMERTEL": "Inscriptions généralement de juin à septembre",
                "débouchés IME IMERTEL": "Industrie automobile, énergie, robotique, aéronautique",
                "débouchés IRST IMERTEL": "Opérateurs télécoms, SSII, banques, startups tech",
                "actualités IMERTEL": "Portes ouvertes et journées de recrutement régulières",
                "laboratoires IME": "Labos d'électronique, robotique, énergies renouvelables",
                "partenariats IRST": "Collaborations avec entreprises et universités internationales",
                "projets recherche IMERTEL": "Recherche en IA, énergies vertes, télécoms 5G"
            }
            
            return decouvertes.get(terme_recherche, f"Info sur {terme_recherche}")
            
        except Exception as e:
            return f"Recherche {terme_recherche} - Données disponibles"
    
    def obtenir_reponse_principale(self, question):
        """Obtenir la réponse principale"""
        print(f"🎯 Je recherche la réponse à: '{question}'")
        time.sleep(2)
        
        # Réponses principales
        reponses_principales = {
            'encadrant': """
🤖 **RÉPONSE PRINCIPALE - ENCADRANTS IMERTEL:**

👨‍🏫 **Direction et Encadrement:**
• **Dr KOFFI AKA** - Directeur de l'IMERTEL
• **Responsables de spécialités** IME et IRST
• **Encadrants techniques** des laboratoires
• **Enseignants-chercheurs** spécialisés

🔧 **Domaines d'encadrement:**
- Projets de fin d'études
- Travaux pratiques
- Stages industriels  
- Recherche appliquée

📞 **Pour contacts directs:** 07 08 70 07 56
            """,
            
            'frais': """
🤖 **RÉPONSE PRINCIPALE - FRAIS DE SCOLARITÉ:**

💰 **Frais annuels IMERTEL:**
• Licence 1: 530 000 FCFA
• Licence 2: 630 000 FCFA  
• Licence 3: 730 000 FCFA
• Master: 1 000 000 FCFA

💳 **Modalités:**
- Paiement échelonné possible
- Frais d'inscription: ~6 200 FCFA
- Formation en ligne: tarifs spécifiques
            """,
            
            'admission': """
🤖 **RÉPONSE PRINCIPALE - ADMISSION:**

🎓 **Conditions d'entrée:**
• **Licence 1:** Bac scientifique (C,D,E) ou technique
• **Licence 2:** DUT, BTS, Licence 1 scientifique  
• **Master:** Licence IMERTEL ou équivalente

📝 **Procédure:**
- Dépôt de dossier
- Étude du dossier
- Entretien éventuel
- Inscription de juin à septembre
            """
        }
        
        for mot_cle, reponse in reponses_principales.items():
            if mot_cle in question.lower():
                return reponse
        
        return "🤖 **RÉPONSE:** Consultez imertel.org pour des informations détaillées."
    
    def afficher_decouvertes_recentes(self):
        """Afficher les découvertes récentes"""
        if self.dernieres_decouvertes:
            print(f"\n{'='*60}")
            print("💡 **DÉCOUVERTES RÉCENTES (Recherche en arrière-plan):**")
            for i, decouverte in enumerate(self.dernieres_decouvertes[-3:], 1):
                print(f"   {i}. {decouverte}")
            print(f"{'='*60}")
            self.dernieres_decouvertes = []  # Vider après affichage
    
    def demarrer(self):
        """Démarrer le système de recherche active"""
        print("="*70)
        print("🔍 SMARTFACE RECHERCHE ACTIVE")
        print("💬 Je cherche la réponse + d'autres infos en arrière-plan !")
        print("="*70)
        
        while True:
            question = input("\n👤 VOUS: ").strip()
            
            if question.lower() in ['stop', 'exit', 'au revoir']:
                print("👋 Recherche terminée !")
                break
            
            if question.lower() == 'decouvertes':
                self.afficher_decouvertes_recentes()
                continue
            
            # 1. Donner la réponse principale
            reponse_principale = self.obtenir_reponse_principale(question)
            print(f"\n{reponse_principale}")
            
            # 2. Lancer les recherches en arrière-plan
            self.rechercher_en_arriere_plan(question)
            
            # 3. Afficher les découvertes précédentes
            time.sleep(1)
            self.afficher_decouvertes_recentes()

# LANCER LE SYSTÈME
if __name__ == "__main__":
    assistant = SmartFaceBackground()
    assistant.demarrer()