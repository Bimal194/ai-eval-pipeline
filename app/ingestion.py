
from fastapi import APIRouter
from app.storage import store_conversation
import asyncio

router = APIRouter()
ingestion_queue = asyncio.Queue()

async def process_queue():
    while True:
        conv = await ingestion_queue.get()
        await store_conversation(conv)
        ingestion_queue.task_done()

# Start background task
asyncio.create_task(process_queue())

@router.post("/ingest")
async def ingest(conversation: dict):
    await ingestion_queue.put(conversation)
    return {"status": "queued for ingestion"}
