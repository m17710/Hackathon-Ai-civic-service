from fastapi import APIRouter, HTTPException
from backend.schemas import ComplaintCreate, ComplaintOut, ComplaintUpdate
from backend.services.ai_analyzer import analyze_complaint
from backend.services.complaint_manager import create_complaint, get_complaints, update_complaint

router = APIRouter(prefix="/complaints", tags=["complaints"])


@router.post("/", response_model=ComplaintOut)
def submit_complaint(payload: ComplaintCreate):
    analysis = analyze_complaint(f"{payload.title} {payload.description}")
    complaint = create_complaint(
        title=payload.title,
        description=payload.description,
        ward=payload.ward,
        location=payload.location,
        category=analysis["category"],
        priority=analysis["priority"],
    )
    return complaint


@router.get("/", response_model=list[ComplaintOut])
def list_complaints():
    return get_complaints()


@router.patch("/{complaint_id}", response_model=ComplaintOut)
def patch_complaint(complaint_id: str, payload: ComplaintUpdate):
    updated = update_complaint(complaint_id, payload)
    if updated is None:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return updated
