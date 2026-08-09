from backend.services.ai_analyzer import analyze_complaint
from backend.services.chatbot import get_chatbot_response


def test_analyze_complaint_returns_category_and_priority():
    result = analyze_complaint("Streetlight is broken near the park and the road is dark")

    assert result["category"] in {"Infrastructure", "Safety", "Waste", "Water", "Traffic"}
    assert result["priority"] in {"low", "medium", "high"}
    assert result["confidence"] >= 0.0


def test_chatbot_uses_ml_prediction_when_groq_unavailable(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    response = get_chatbot_response("There is a broken streetlight near the park")

    assert "Predicted category" in response
    assert "Predicted priority" in response
