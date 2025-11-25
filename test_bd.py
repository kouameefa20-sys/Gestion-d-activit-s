# test_bd.py - Test de la base de données
from database import DatabaseManager

def test_bd():
    db = DatabaseManager()
    
    questions_test = [
        "Quelles sont les spécialités ?",
        "Combien coûte la licence 1 ?",
        "Que propose l'IME ?",
        "Que propose l'IRST ?",
        "Conditions admission licence 1 ?",
        "Quels sont les contacts ?",
        "Quelles salles de TP ?",
        "Bonjour"  # Doit retourner None
    ]
    
    for question in questions_test:
        print(f"\n🔍 QUESTION: '{question}'")
        reponse = db.search_answer(question)
        if reponse:
            print(f"✅ RÉPONSE: {reponse}")
        else:
            print(f"❌ AUCUNE RÉPONSE TROUVÉE")
    
    db.close()

if __name__ == "__main__":
    test_bd()