import requests
from backend.config import GEMINI_API_KEY
from backend.services.ai_analyzer import analyze_complaint


def get_chatbot_response(message: str) -> str:
    analysis = analyze_complaint(message)
    prediction_text = (
        f"Predicted category: {analysis.get('category', 'Unknown')}\n"
        f"Predicted priority: {analysis.get('priority', 'medium')}\n"
        f"Confidence: {analysis.get('confidence', 0.0):.2f}"
    )

    if not GEMINI_API_KEY:
        return (
            "Gemini API key is not configured. Using local ML prediction instead.\n\n"
            + prediction_text
        )

    try:
        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {
                            "text": (
                                "You are a helpful civic services assistant. Answer user questions about complaints, municipal services, status updates, and city processes in a concise and friendly way.\n\n"
                                f"User message: {message}\n\nAdditional context from local ML prediction:\n{prediction_text}"
                            )
                        }
                    ],
                }
            ],
            "generationConfig": {"temperature": 0.2},
        }
        headers = {"Content-Type": "application/json"}
        response = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}",
            json=payload,
            headers=headers,
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception as exc:
        return (
            f"The chatbot is unavailable right now: {exc}\n\n"
            f"Fallback ML prediction:\n{prediction_text}"
        )
