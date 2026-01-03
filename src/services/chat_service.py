import os
import logging # Added
from typing import List
from qdrant_client import QdrantClient, models
from fastembed import TextEmbedding
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

from chatbot_backend.src.models.schema import ChatResponse, Source

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
COLLECTION_NAME = "my_rag_collection" # Must match ingest.py

class ChatService:
    def __init__(self):
        self.qdrant_client = QdrantClient(url=QDRANT_URL)
        self.embedding_model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
        
        # Initialize LLMs (prioritize Google GenAI if key is present, otherwise OpenAI)
        if GOOGLE_API_KEY:
            self.llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=GOOGLE_API_KEY)
        elif OPENAI_API_KEY:
            self.llm = ChatOpenAI(model="gpt-3.5-turbo", api_key=OPENAI_API_KEY)
        else:
            raise ValueError("No LLM API key found. Please set either GOOGLE_API_KEY or OPENAI_API_KEY.")

        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                SystemMessage(
                    content=(
                        "You are a helpful AI assistant. "
                        "Use the following pieces of retrieved context to answer the question. "
                        "If you don't know the answer, just say that you don't know. "
                        "Keep the answer concise and to the point."
                    )
                ),
                HumanMessage(content="Context: {context}"),
                HumanMessage(content="Question: {question}"),
            ]
        )

    def retrieve_context(self, query: str, top_k: int = 4) -> List[Source]:
        """
        Retrieves relevant context from Qdrant based on the user query.
        """
        query_vector = self.embedding_model.embed([query]).tolist()[0]
        
        search_result = self.qdrant_client.search(
            collection_name=COLLECTION_NAME,
            query_vector=query_vector,
            limit=top_k,
            append_payload=True,
        )

        sources = []
        for hit in search_result:
            sources.append(
                Source(
                    document_id=str(hit.id),
                    content=hit.payload["text"],
                    score=hit.score,
                )
            )
        return sources

    def generate_response(self, user_message: str) -> ChatResponse:
        """
        Orchestrates the RAG flow to generate a chatbot response.
        """
        logger.info(f"Received query: '{user_message}'")
        # 1. Retrieve context
        retrieved_sources = self.retrieve_context(user_message)
        context = "\n\n".join([s.content for s in retrieved_sources])
        logger.debug(f"Retrieved context: {context[:200]}...")

        # 2. Prepare prompt for LLM
        filled_prompt = self.prompt_template.invoke({"context": context, "question": user_message})

        # 3. Call LLM
        llm_response = self.llm.invoke(filled_prompt)
        
        response_obj = ChatResponse(
            response=llm_response.content,
            sources=retrieved_sources
        )
        logger.info(f"Generated response: '{response_obj.response[:200]}...'")
        return response_obj

if __name__ == "__main__":
    # Example usage (for testing purposes)
    chat_service = ChatService()
    
    # Ensure Qdrant has data by running ingest.py first
    
    # Example query
    # user_query = "What is the main topic of the book?"
    # response = chat_service.generate_response(user_query)
    # print(f"Chatbot: {response.response}")
    # if response.sources:
    #     print("\nSources:")
    #     for source in response.sources:
    #         print(f"- Content: {source.content[:100]}...")
    #         print(f"  Score: {source.score}")
