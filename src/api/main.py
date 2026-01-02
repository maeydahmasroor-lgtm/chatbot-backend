from fastapi import FastAPI
from src.models.chat import ChatRequest, ChatResponse

app = FastAPI(
    title="Chatbot Backend",
    description="A chatbot backend service using FastAPI, LangChain, and a RAG model.",
    version="0.1.0",
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Chatbot Backend"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Receives a chat message and returns a response from the chatbot.
    """
    # For now, just echo the message back as a dummy response
    response_text = f"You said: {request.message}"
    
    return ChatResponse(response=response_text)
