import os
import pickle
from pathlib import Path
from typing import Dict

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "ml" / "models"

CATEGORY_LABELS = ["Infrastructure", "Safety", "Waste", "Water", "Traffic"]
PRIORITY_LABELS = ["low", "medium", "high"]


def build_summary(text: str) -> str:
    text = text.strip()
    if not text:
        return "No summary available."
    if len(text) > 140:
        return text[:137] + "..."
    return text


def _load_model_artifacts():
    if not (MODEL_DIR / "category_model.pkl").exists() or not (MODEL_DIR / "priority_model.pkl").exists():
        return None
    with open(MODEL_DIR / "category_model.pkl", "rb") as f:
        category_model = pickle.load(f)
    with open(MODEL_DIR / "priority_model.pkl", "rb") as f:
        priority_model = pickle.load(f)
    with open(MODEL_DIR / "category_vectorizer.pkl", "rb") as f:
        category_vectorizer = pickle.load(f)
    with open(MODEL_DIR / "priority_vectorizer.pkl", "rb") as f:
        priority_vectorizer = pickle.load(f)
    return category_model, category_vectorizer, priority_model, priority_vectorizer


def analyze_complaint(text: str) -> Dict[str, object]:
    artifacts = _load_model_artifacts()
    if artifacts is None:
        return {
            "category": "Infrastructure",
            "priority": "medium",
            "confidence": 0.72,
        }

    category_model, category_vectorizer, priority_model, priority_vectorizer = artifacts
    category_text = category_vectorizer.transform([text])
    priority_text = priority_vectorizer.transform([text])
    category_pred = category_model.predict(category_text)[0]
    priority_pred = priority_model.predict(priority_text)[0]

    return {
        "category": str(category_pred),
        "priority": str(priority_pred),
        "confidence": 0.85,
        "summary": build_summary(text),
        "category_confidence": 0.85,
    }
