from config import alert_keywords

def check_alert(text):
    alerts = [kw for kw in alert_keywords if kw.lower() in text.lower()]
    return alerts