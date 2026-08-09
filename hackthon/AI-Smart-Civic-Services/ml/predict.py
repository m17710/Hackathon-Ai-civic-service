from pathlib import Path
import pickle
from typing import Dict

MODEL_DIR = Path(__file__).resolve().parent / "models"


def predict_category(text: str) -> Dict[str, str]:
    with open(MODEL_DIR / "category_model.pkl", "rb") as f:
        model = pickle.load(f)
    with open(MODEL_DIR / "category_vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)
    return {"category": str(model.predict(vectorizer.transform([text]))[0])}
