import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# Configuration
MODEL_PATH = "./dziri_hate_speech_model"
CONFIDENCE_THRESHOLD = 0.7
SEGMENT_MIN_CONFIDENCE = 0.5

# Load model
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
device = "cuda" if torch.cuda.is_available() else "cpu"
model = model.to(device)

def extract_hate_segments(text):
    """Accurately extracts hate phrases with character positions"""
    # Tokenize the text and get offsets
    encoding = tokenizer(text, return_offsets_mapping=True, truncation=False)
    input_ids = encoding["input_ids"]
    offsets = encoding["offset_mapping"]
    
    hate_segments = []
    current_segment = None
    
    for i, (token_id, (start, end)) in enumerate(zip(input_ids, offsets)):
        # Skip special tokens
        if token_id in [tokenizer.cls_token_id, tokenizer.sep_token_id, tokenizer.pad_token_id]:
            continue
            
        # Create input for single token
        inputs = {
            "input_ids": torch.tensor([[tokenizer.cls_token_id, token_id, tokenizer.sep_token_id]]).to(device),
            "attention_mask": torch.tensor([[1, 1, 1]]).to(device)
        }
        
        with torch.no_grad():
            outputs = model(**inputs)
            probs = torch.softmax(outputs.logits, dim=1)
            hate_prob = probs[0][1].item()
        
        if hate_prob > SEGMENT_MIN_CONFIDENCE:
            if current_segment is None:
                current_segment = {
                    "start": start,
                    "end": end,
                    "confidence": hate_prob
                }
            else:
                current_segment["end"] = end
                current_segment["confidence"] = max(current_segment["confidence"], hate_prob)
        else:
            if current_segment is not None:
                hate_segments.append(current_segment)
                current_segment = None
    
    if current_segment is not None:
        hate_segments.append(current_segment)
    
    # Convert to text segments
    results = []
    for seg in hate_segments:
        results.append({
            "text": text[seg["start"]:seg["end"]],
            "start": seg["start"],
            "end": seg["end"],
            "confidence": seg["confidence"]
        })
    
    return results

def analyze_text(text):
    result = {
        "text": text,
        "is_hate": False,
        "hate_segments": []
    }
    
    # Full text prediction
    inputs = tokenizer(text, return_tensors="pt", truncation=True).to(device)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)
    
    result["full_confidence"] = probs[0][1].item()
    result["is_hate"] = result["full_confidence"] > CONFIDENCE_THRESHOLD
    
    if result["is_hate"]:
        result["hate_segments"] = extract_hate_segments(text)
    
    return result

test_texts = [
        "نكرهك ya lkhmaj",
        "أنت كافر يا عدو الله",
        "يا المروكي روح بوس يد الملك",
        "7na bakri kna 3andna l7a9",
        "أنت عار على الجزائر",
        "يحيا الجيش الوطني الشعبي",
        " 🥵 بوتين يخدم عند تبون",
        "تبون هو الرئيس",
        "الله لا تربحك يا سلال",
        "YA CHBAB ! YA L3AMI9 ! na7kmek ngat3ak",
        "الراس يطير صدقني الراس يطير يا جدك",
        "تجي معايا نتسابق في الحقول 🥹 ؟",
        "Nchllh fiha khir",
        "صحا رمضانكم يا جماعة",
        "يا الحركي يا الخاين ارجع لفرنسا",
]

for text in test_texts:
    analysis = analyze_text(text)
    print(f"Text: {analysis['text']}")
    print(f"Hate detected: {"🚨 HATE SPEECH" if analysis['is_hate'] else "✅ Normal"} (Confidence: {analysis['full_confidence']:.2f})")
    
    if analysis["hate_segments"]:
        print("Offensive segments:")
        for seg in analysis["hate_segments"]:
            print(f"- '{seg['text']}' (Confidence: {seg['confidence']:.2f})")
    print("-" * 60)