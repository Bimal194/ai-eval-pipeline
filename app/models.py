
from pydantic import BaseModel
from typing import List, Dict, Optional

class ToolCall(BaseModel):
    tool_name: str
    parameters: Dict
    result: Dict
    latency_ms: int

class Turn(BaseModel):
    turn_id: int
    role: str
    content: str
    tool_calls: Optional[List[ToolCall]] = []

class Feedback(BaseModel):
    user_rating: Optional[int]
    ops_review: Optional[Dict]
    annotations: Optional[List[Dict]]

class Conversation(BaseModel):
    conversation_id: str
    agent_version: str
    turns: List[Turn]
    feedback: Optional[Feedback]
    metadata: Dict
