from fastapi import APIRouter
from pydantic import BaseModel
from backend.services.chatbot import get_chatbot_response

router = APIRouter(prefix="/admin", tags=["admin"])


class ChatRequest(BaseModel):
    message: str


@router.get("/dashboard")
def admin_dashboard():
    return {"message": "Admin dashboard placeholder"}


@router.post("/chat")
def admin_chat(payload: ChatRequest):
    return {"reply": get_chatbot_response(payload.message)}
