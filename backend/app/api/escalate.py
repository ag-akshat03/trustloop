from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def escalate(user_id: str, summary: dict):
    return {
        "status": "Escalated to Human",
        "summary": summary
    }
