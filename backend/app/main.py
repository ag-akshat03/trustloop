from fastapi import FastAPI
from app.api.chat import router as chat_router
from app.api.escalate import router as escalate_router

app = FastAPI(title="TRUSTLOOP API")

app.include_router(chat_router, prefix="/chat")
app.include_router(escalate_router, prefix="/escalate")

@app.get("/health")
def health():
    return {"status": "ok"}
