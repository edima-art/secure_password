import re

def check_complexity(password):
    score = 0
    feedback = []
    
    # Critères de longueur [cite: 24]
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Trop court (min 8 caractères).")

    # Diversité des caractères [cite: 25]
    if re.search(r"[A-Z]", password): score += 1
    else: feedback.append("Ajoutez des majuscules.")
    
    if re.search(r"\d", password): score += 1
    else: feedback.append("Ajoutez des chiffres.")
    
    if re.search(r"[!@#$%^&*()\-=_+]", password): score += 1
    else: feedback.append("Ajoutez des caractères spéciaux.")

    # Vérification des motifs faibles [cite: 26]
    weak_patterns = ["123", "password", "qwerty", "admin"]
    if any(pattern in password.lower() for pattern in weak_patterns):
        score = 0
        feedback.append("Motif commun détecté (ex: '123').")

    # Résultat [cite: 28]
    if score >= 5: return "Fort", feedback
    if score >= 3: return "Moyen", feedback
    return "Faible", feedback
