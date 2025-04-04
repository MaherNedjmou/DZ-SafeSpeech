from app.models.model_loader import predict_hate_speech
from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter()

class TextInput(BaseModel):
    text: str

@router.post("/predict/")
def predict_text(input: TextInput):
    result = predict_hate_speech(input.text)
    return {"text": input.text, "prediction": result}
