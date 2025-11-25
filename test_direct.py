# test_direct.py
from database import DatabaseManager

db = DatabaseManager()
result = db.search_answer("ime")
print("Résultat:", result)