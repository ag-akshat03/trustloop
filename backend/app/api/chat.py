from fastapi import APIRouter
from app.schemas import ChatRequest
from app.models.intent import get_intent
from app.models.sentiment import get_sentiment
from app.core.confidence import is_low_confidence
from app.core.repetition import is_repeated
from app.core.emotion import emotion_trend
from app.core.drift import context_drift
from app.core.decision_engine import decide_action

router = APIRouter()
memory = {}

@router.post("/")
def chat(req: ChatRequest):
    history = memory.get(req.user_id, [])

    intent, confidence = get_intent(req.message)
    sentiment = get_sentiment(req.message)

    sentiments = [get_sentiment(m) for m in history[-3:]] + [sentiment]

    action = decide_action(
        is_low_confidence(confidence),
        is_repeated(req.message, history),
        emotion_trend(sentiments),
        context_drift(intent, history[-1] if history else "")
    )

    memory.setdefault(req.user_id, []).append(req.message)

    return {
        "action": action,
        "intent": intent,
        "confidence": confidence
    }




