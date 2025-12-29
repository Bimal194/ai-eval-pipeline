
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from app.ingestion import router as ingest_router
from app.evaluate_api import router as eval_router

app = FastAPI(title="AI Agent Evaluation Pipeline")

app.include_router(ingest_router)
app.include_router(eval_router)
