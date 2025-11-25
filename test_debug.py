# test_debug.py - Test de débogage complet
from database import DatabaseManager

def test_questions_specifiques():
    print("🔍 TEST DE DÉBOGAGE COMPLET")
    print("=" * 60)
    
    db = DatabaseManager()
    
    # Questions de test
    questions_test = [
        "ime",
        "IME",
        "Que propose l'IME ?",
        "Qu'est-ce que l'IME ?",
        "c'est quoi l'IME",
        "irst",
        "IRST", 
        "Que propose l'IRST ?",
        "spécialités",
        "filières"
    ]
    
    for question in questions_test:
        print(f"\n🎯 QUESTION: '{question}'")
        print(f"📝 Question en minuscules: '{question.lower()}'")
        print(f"🔍 'ime' dans question: {'ime' in question.lower()}")
        print(f"🔍 'irst' dans question: {'irst' in question.lower()}")
        
        reponse = db.search_answer(question)
        
        if reponse:
            print(f"✅ RÉPONSE TROUVÉE: {reponse}")
        else:
            print(f"❌ AUCUNE RÉPONSE")
    
    db.close()

if __name__ == "__main__":
    test_questions_specifiques()