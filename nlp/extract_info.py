import re

def extract_info(text):
    # Exemple simple : dates et montants
    dates = re.findall(r'\b\d{1,2}/\d{1,2}/\d{2,4}\b', text)
    amounts = re.findall(r'\b\d+[.,]?\d*\s?(€|USD)?\b', text)
    return {"dates": dates, "amounts": amounts}