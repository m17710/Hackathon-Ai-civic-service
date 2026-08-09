from fastapi import APIRouter
from backend.services.complaint_manager import get_complaints

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary")
def analytics_summary():
    complaints = get_complaints()
    categories = {}
    priorities = {}

    for complaint in complaints:
        category = complaint.get("category") or "Other"
        priority = complaint.get("priority") or "medium"
        categories[category] = categories.get(category, 0) + 1
        priorities[priority] = priorities.get(priority, 0) + 1

    status_summary = {
        "submitted": sum(1 for item in complaints if item.get("status") == "submitted"),
        "in_progress": sum(1 for item in complaints if item.get("status") == "in_progress"),
        "resolved": sum(1 for item in complaints if item.get("status") == "resolved"),
    }

    summary = {
        "total_complaints": len(complaints),
        "categories": categories,
        "priorities": priorities,
        "statuses": {
            "submitted": status_summary["submitted"],
            "in_progress": status_summary["in_progress"],
            "resolved": status_summary["resolved"],
            "open": status_summary["submitted"] + status_summary["in_progress"],
        },
    }

    return {
        "summary": summary,
        "total_complaints": summary["total_complaints"],
        "categories": summary["categories"],
        "priorities": summary["priorities"],
        "statuses": summary["statuses"],
    }
