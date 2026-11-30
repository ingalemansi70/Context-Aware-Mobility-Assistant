# sign_meaning.py - understands the meaning of board part

SIGN_MEANINGS = {
    "NO RIGHT TURN": "Aage right mat mudna, mana hai",
    "NO LEFT TURN": "Aage left mat mudna, mana hai",
    "NO ENTRY": "Aage jaana mana hai, ruk jaiye",
    "STOP": "Ruk jaiye, aage rasta band hai",
    "DANGER": "Aage khatra hai, dhyan se chaliye",
    "CAUTION": "Aage dhyan se chaliye",
    "WASHROOM": "Washroom aage hai",
    "EXIT": "Bahar nikalne ka rasta aage hai",
    "ENTRY": "Andar jaane ka rasta aage hai",
    "PARKING": "Parking aage hai",
    "HOSPITAL": "Hospital aage hai",
    "SCHOOL": "School aage hai, dhire chaliye",
    "SPEED BREAKER": "Aage speed breaker hai, dhire chaliye",
    "STAIRS": "Aage seedhi hai, dhyan se chadhiye",
    "LIFT": "Lift aage hai",
}

def get_sign_meaning(text):
    if not text:
        return "Board par kuch likha hai, samajh nahi aaya"
    
    text = text.upper().strip()
    
    # Pehle pura board match karo
    if text in SIGN_MEANINGS:
        return SIGN_MEANINGS[text]
    
    # Agar pura match na ho to andar ka word dhoondho
    for key, meaning in SIGN_MEANINGS.items():
        if key in text:
            return meaning
            
    # Kuch bhi match na ho to wahi text bol do
    return f"Board par likha hai - {text}"