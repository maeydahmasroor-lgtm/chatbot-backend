# Chatbot Backend

This project implements a Retrieval Augmented Generation (RAG) chatbot backend using FastAPI, LangChain, Qdrant, and FastEmbed. It provides an API endpoint to interact with a Large Language Model (LLM) using context retrieved from a Qdrant vector database.

## Features

- **FastAPI Backend**: A robust and high-performance API for handling chat requests.
- **RAG Architecture**: Leverages Qdrant for efficient context retrieval to enhance LLM responses.
- **Flexible LLM Integration**: Supports OpenAI and Google Genai models via LangChain.
- **FastEmbed**: Efficient local embedding generation.
- **Environment Variable Management**: Configuration via `.env` files.

## Setup

Follow these steps to get the project up and running locally.

### 1. Prerequisites

- Python 3.12+
- `uv` (Fast and modern Python package installer and resolver)
- Docker (for running Qdrant locally)

### 2. Clone the Repository

```bash
# Assuming you are in the parent directory of chatbot-backend
git clone <repository_url>
cd chatbot-backend
```

### 3. Install Dependencies

Using `uv` to install dependencies:

```bash
uv venv
uv pip install .
```
This command installs dependencies from `pyproject.toml`.

### 4. Environment Variables

Create a `.env` file in the `chatbot-backend/` root directory based on the `.env.example` file.

```bash
cp .env.example .env
```

Edit the `.env` file and fill in your API keys and Qdrant URL:

```ini
QDRANT_URL="http://localhost:6333" # Or your Qdrant instance URL
GOOGLE_API_KEY="your_google_api_key_here" # Required for Google Genai LLM
OPENAI_API_KEY="your_openai_api_key_here" # Required for OpenAI LLM
```
**Note**: You need at least one of `GOOGLE_API_KEY` or `OPENAI_API_KEY`.

### 5. Start Qdrant (Local)

If you're running Qdrant locally, you can use Docker:

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage \
    qdrant/qdrant
```
Replace `$(pwd)/qdrant_storage` with an absolute path if you're not on Linux/macOS. For Windows, it might be `C:\path\to\your\qdrant_storage`.

### 6. Ingest Data

Before you can query the chatbot, you need to ingest your data into Qdrant. Place your `book.txt` file in the `chatbot-backend/` directory.

Then, run the ingestion script:

```bash
uv run python src/ingest.py
```

### 7. Run the FastAPI Application

Start the FastAPI application using `uvicorn`:

```bash
uv run uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`.

## API Endpoints

### `/api/chat` (POST)

Handles chat requests and provides responses from the LLM based on retrieved context.

- **Request Body**: `ChatRequest` (JSON)
  ```json
  {
    "message": "Your question here",
    "user_id": "optional_user_id",
    "session_id": "optional_session_id"
  }
  ```
- **Response Body**: `ChatResponse` (JSON)
  ```json
  {
    "response": "The chatbot's answer",
    "sources": [
      {
        "document_id": "source_document_id",
        "content": "Snippet of the source content",
        "score": 0.95
      }
    ]
  }
  ```

## Development

### Running Tests

(No tests have been implemented yet, but this section is a placeholder.)

```bash
# pytest
```

---

*This README was generated automatically.*
