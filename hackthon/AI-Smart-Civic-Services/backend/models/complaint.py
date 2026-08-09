from pydantic import BaseModel
from typing import Optional


class Complaint(BaseModel):
    id: Optional[str] = None
    title: str
    description: str
    ward: Optional[str] = None
    location: Optional[str] = None
    category: Optional[str] = None
    priority: Optional[str] = None
    status: str = "submitted"
