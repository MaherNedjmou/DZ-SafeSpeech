import re
import torch
import google.generativeai as genai
from transformers import AutoModelForSequenceClassification, AutoTokenizer

genai.configure(api_key="AIzaSyAXA16B6rjzgkmPw9lIApoYJyWPY4sL0CI")

MODEL_PATH = r"C:\Users\samin\Downloads\WANLP-Project\model\dziri_hate_speech_model"

def load_model():
    print(f" Chargement du modèle depuis : {MODEL_PATH}")
    
    try:
        model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH, local_files_only=True)
        tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, local_files_only=True)
        print("✅ Modèle chargé avec succès !")
        return model, tokenizer
    except Exception as e:
        print(f" Erreur de chargement du modèle : {e}")
        raise e

model, tokenizer = load_model()

def extract_info_from_text(response_text):
    """ Essaie d'extraire le type et la description d'un texte brut en utilisant des regex. """
    
    type_pattern = re.search(r"(?i)Type\s*:\s*(.+)", response_text)
    description_pattern = re.search(r"(?i)Description\s*:\s*(.+)", response_text)
    
    extracted_type = type_pattern.group(1).strip() if type_pattern else "Non spécifié"
    extracted_description = description_pattern.group(1).strip() if description_pattern else "Aucune description disponible"
    
    return extracted_type, extracted_description

def classify_hate_speech(text):
    """ Envoie le texte à Gemini API et extrait le type de discours haineux + description. """
    
    prompt = f"""
    Classifie le texte suivant en type de discours haineux et fournis une description détaillée.
    Réponds sous la forme :
    
    Type : [Nom du type]
    Description : [Explication détaillée]
    
    Texte: "{text}"
    """
    
    try:
        response = genai.GenerativeModel("gemini-1.5-flash-002").generate_content(prompt)
        response_text = response.text.strip() 

        return extract_info_from_text(response_text)

    except Exception as e:
        print(f" Erreur avec l'API Gemini: {e}")
        return "Erreur", str(e)

def predict_hate_speech(text: str):
    """ Prédit si un texte est un discours haineux, et si oui, détermine son type. """
    
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)
    
    with torch.no_grad():
        outputs = model(**inputs)

    probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
    predicted_class = torch.argmax(probs, dim=-1).item()
    
    if predicted_class == 1:  
        hate_type, description = classify_hate_speech(text)
    else:
        hate_type, description = "Non haineux", "Le texte ne contient pas de discours haineux."

    return {
        "text": text,
        "hate_speech": bool(predicted_class),
        "confidence": probs.tolist(),
        "type": hate_type,
        "description": description
    }





# انت خائن الوطن يمجرم