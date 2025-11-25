# database.py - BASE DE DONNÉES IMERTEL COMPLÈTE
import unicodedata

class DatabaseManager:
    def __init__(self, db_name="imertel_db.sqlite"):
        print("✅ DatabaseManager IMERTEL initialisé")
    
    def connect(self): 
        pass
    
    def create_tables(self): 
        pass
    
    def insert_imertel_data(self): 
        pass
    
    def close(self): 
        pass
    
    def search_answer(self, question):
        """Recherche avec reconnaissance ULTRA-AMÉLIORÉE"""
        question_lower = question.lower()
        
        # Normaliser la question (enlever accents)
        def remove_accents(text):
            return ''.join(c for c in unicodedata.normalize('NFD', text) 
                          if unicodedata.category(c) != 'Mn')
        
        question_normalized = remove_accents(question_lower)
        print(f"🔍 Recherche normalisée: '{question_normalized}'")
        
        # ADMISSION - Reconnaissance ULTRA-LARGE
        if any(word in question_normalized for word in ['admission', 'condition', 'inscription', 'admis', 'critere', 'comment se passe', 'procedure']):
            if 'licence 1' in question_normalized or 'licence1' in question_normalized:
                return "Licence 1 : Bac scientifique (C, D, E) ou technique."
            elif 'licence 2' in question_normalized or 'licence2' in question_normalized:
                return "Licence 2 : DUT, BTS technique, ou Licence 1 scientifique."
            elif 'licence 3' in question_normalized or 'licence3' in question_normalized:
                return "Licence 3 : Licence 2 validée ou équivalente."
            elif 'master' in question_normalized or 'masters' in question_normalized:
                return "Master : Licence IMERTEL (accès direct) ou licence équivalente sur étude de dossier."
            else:
                return "Admission : Bac scientifique pour Licence 1, diplôme technique pour Licence 2, licence pour Master."
        
        # FRAIS - Reconnaissance ULTRA-LARGE
        if any(word in question_normalized for word in ['frais', 'prix', 'cout', 'combien', 'scolarite', 'coute', 'tarif']):
            if 'licence 1' in question_normalized or 'licence1' in question_normalized:
                return "Licence 1 : 530 mille FCFA en présentiel."
            elif 'licence 2' in question_normalized or 'licence2' in question_normalized:
                return "Licence 2 : 630 mille FCFA en présentiel."
            elif 'licence 3' in question_normalized or 'licence3' in question_normalized:
                return "Licence 3 : 730 mille FCFA en présentiel."
            elif 'master' in question_normalized or 'masters' in question_normalized:
                if 'ligne' in question_normalized:
                    return "Master en ligne : 1,5 million FCFA."
                else:
                    return "Master présentiel : 1 million FCFA."
            elif 'ligne' in question_normalized:
                return "Formation en ligne : Licence 1,1 million FCFA, Master 1,5 million FCFA."
            else:
                return "Frais de scolarité : Licence 1 (530k), Licence 2 (630k), Licence 3 (730k), Master (1M) FCFA."
        
        # IME - Reconnaissance large
        if any(word in question_normalized for word in ['ime', 'mecatronique', 'energetique']):
            return "IME : Ingénierie Mécatronique et Énergétique. Domaines : Mécanique, Électronique, Automatisme, Énergétique."
        
        # IRST - Reconnaissance large
        if any(word in question_normalized for word in ['irst', 'reseau', 'telecom', 'telecommunication']):
            return "IRST : Ingénierie des Réseaux et Télécommunications. Domaines : Intelligence Artificielle, Sécurité informatique, Big Data."
        
        # CONTACTS - Reconnaissance large
        if any(word in question_normalized for word in ['contact', 'telephone', 'email', 'adresse', 'site', 'numero']):
            return "Contacts IMERTEL : 07 08 70 07 56 - imertel.uthib@gmail.com - www.imertel.org"
        
        # SALLES TP - Reconnaissance large
        if any(word in question_normalized for word in ['salle', 'tp', 'travaux pratique', 'laboratoire', 'pratique']):
            return "9 salles de TP spécialisées : mécanique, électronique, télécommunications, robotique."
        
        # SPÉCIALITÉS GÉNÉRALES
        if any(word in question_normalized for word in ['specialite', 'specialites', 'filiere', 'filieres', 'formation', 'formations']):
            return "IMERTEL propose deux spécialités : IME (Mécatronique et Énergétique) et IRST (Réseaux et Télécommunications)."
        
        print("❌ Aucune règle correspondante")
        return None