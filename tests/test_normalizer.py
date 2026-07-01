from src.normalizer import *

print(normalize_email(" TEST@GMAIL.COM "))
print(normalize_phone("9876543210"))
print(normalize_skills(["python", "ML", "sql", "Git", "Python"]))
print(normalize_date("January 2024"))
print(clean_text("   Hello    World   "))