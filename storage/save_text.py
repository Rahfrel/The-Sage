import os
from datetime import datetime

def save_text(text, folder="outputs/"):
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(folder, f"text_{timestamp}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path