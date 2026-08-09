from typing import List, Dict, Optional
from uuid import uuid4

from backend.database.mongodb import get_database
from backend.schemas import ComplaintUpdate

_COMPLAINTS: List[Dict[str, object]] = []


def create_complaint(title: str, description: str, ward: Optional[str] = None, location: Optional[str] = None, category: Optional[str] = None, priority: Optional[str] = None) -> Dict[str, object]:
    complaint = {
        "id": str(uuid4()),
        "title": title,
        "description": description,
        "ward": ward,
        "location": location,
        "category": category,
        "priority": priority,
        "status": "submitted",
    }

    db = get_database()
    if db is not None:
        try:
            db.complaints.insert_one(complaint)
            return complaint
        except Exception:
            pass

    _COMPLAINTS.append(complaint)
    return complaint


def get_complaints() -> List[Dict[str, object]]:
    db = get_database()
    if db is not None:
        try:
            docs = list(db.complaints.find({}, {"_id": 0}))
            return docs
        except Exception:
            pass
    return list(_COMPLAINTS)


def update_complaint(complaint_id: str, payload: ComplaintUpdate) -> Optional[Dict[str, object]]:
    db = get_database()
    if db is not None:
        try:
            updated = db.complaints.find_one_and_update(
                {"id": complaint_id},
                {"$set": payload.model_dump(exclude_unset=True)},
                return_document=True,
            )
            if updated is not None:
                updated.pop("_id", None)
                return updated
        except Exception:
            pass

    for complaint in _COMPLAINTS:
        if complaint.get("id") == complaint_id:
            for key, value in payload.model_dump(exclude_unset=True).items():
                complaint[key] = value
            return complaint
    return None
