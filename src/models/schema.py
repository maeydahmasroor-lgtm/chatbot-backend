from typing import List, Optional
from pydantic import BaseModel

class Source(BaseModel):
    document_id: str
    content: str
    score: float

class ChatRequest(BaseModel):
    user_id: Optional[str] = None
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    sources: Optional[List[Source]] = None
