import streamlit as st
from ocr.pdf_ocr import pdf_to_text
from ocr.image_ocr import image_to_text
from nlp.extract_info import extract_info
from nlp.summarize import summarize_text
from alerts.alert_utils import check_alert
from storage.save_text import save_text

st.title("Smart Document Analyzer")

uploaded_file = st.file_uploader("Téléversez PDF ou image", type=["pdf", "png", "jpg", "jpeg"])
if uploaded_file:
    st.info("Analyse en cours...")
    
    # OCR
    if uploaded_file.type == "application/pdf":
        text = pdf_to_text(uploaded_file)
    else:
        text = image_to_text(uploaded_file)
    
    st.subheader("Texte extrait")
    st.text_area("Texte", text, height=200)
    
    # Extraction infos
    info = extract_info(text)
    st.subheader("Informations clés détectées")
    st.json(info)
    
    # Résumé
    summary = summarize_text(text)
    st.subheader("Résumé automatique")
    st.write(summary)
    
    # Alertes
    alerts = check_alert(text)
    if alerts:
        st.warning(f"Alerte détectée: {alerts}")
    
    # Sauvegarde
    save_text(text)
    st.success("Texte extrait sauvegardé dans outputs/")