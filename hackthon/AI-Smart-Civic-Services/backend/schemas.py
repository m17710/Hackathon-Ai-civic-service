from pydantic import BaseModel, Field
from typing import Optional, List


class ComplaintCreate(BaseModel):
    title: str = Field(..., min_length=3)
    description: str = Field(..., min_length=5)
    ward: Optional[str] = None
    location: Optional[str] = None


class ComplaintOut(BaseModel):
    id: str
    title: str
    description: str
    ward: Optional[str] = None
    location: Optional[str] = None
    category: Optional[str] = None
    priority: Optional[str] = None
    status: str = "submitted"


class ComplaintUpdate(BaseModel):
    status: Optional[str] = None
    assigned_department: Optional[str] = None
