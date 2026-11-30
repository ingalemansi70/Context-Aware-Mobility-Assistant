# sign_meaning.py - Maps detected signboard text to its contextual meaning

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
    """
    Returns the contextual Hindi meaning for the detected signboard text.
    Falls back to the raw text if no predefined meaning is found.
    """
    if not text:
        return "Board par kuch likha hai, samajh nahi aaya"
    
    text = text.upper().strip()
    
    # Check for an exact match with a known sign
    if text in SIGN_MEANINGS:
        return SIGN_MEANINGS[text]
    
    # Check for a partial match if exact match is not found
    for key, meaning in SIGN_MEANINGS.items():
        if key in text:
            return meaning
            
    # Return the detected text if no meaning is mapped
    return f"Board par likha hai - {text}"