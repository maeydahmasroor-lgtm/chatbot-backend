from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    user_id: Optional[str] = None
    message: str
    session_id: Optional[str] = None

class Source(BaseModel):
    document_id: str
    content: str
    score: float

class ChatResponse(BaseModel):
    response: str
    sources: Optional[List[Source]] = None
