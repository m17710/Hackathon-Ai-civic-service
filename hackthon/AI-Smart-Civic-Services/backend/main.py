from fastapi import FastAPI
from backend.routes import complaints, admin, analytics

app = FastAPI(title="AI Smart Civic Services", version="1.0.0")

app.include_router(complaints.router)
app.include_router(admin.router)
app.include_router(analytics.router)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "AI Smart Civic Services"}
