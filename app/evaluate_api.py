
from fastapi import APIRouter, HTTPException
from app.storage import store_evaluation, get_evaluation, get_conversation
from app.orchestrator import EvaluationOrchestrator

router = APIRouter()
orchestrator = EvaluationOrchestrator()

@router.post("/evaluate/{conversation_id}")
async def evaluate(conversation_id: str):
    conv = await get_conversation(conversation_id)
    if not conv:
        raise HTTPException(404, "Conversation not found")
    result = await orchestrator.run(conv)
    await store_evaluation(conversation_id, result)
    return result

@router.get("/results/{conversation_id}")
def results(conversation_id: str):
    return get_evaluation(conversation_id)
