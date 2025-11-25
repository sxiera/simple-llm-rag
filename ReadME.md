# RAG Chatbot

A simple Retrieval-Augmented Generation (RAG) chatbot using:

- **FastAPI** (backend API)  
- **Streamlit** (frontend UI)  
- **LangChain** (RAG pipeline)  
- **Azure OpenAI** (LLM + embeddings)  
- **uv** (Python environment & dependency manager)

---

## 1. Install uv

If you do not have `uv` installed:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 2. Install Dependencies

```bash
uv sync
```

## 3. Activate the Environment 

```bash
source .venv/bin/activate
```

## 4. Add your .env file
```bash
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=
CHAT_MODEL_NAME=
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_API_VERSION=
EMBEDDING_MODEL_NAME=
```

##  5. Run the FastAPI backend
```bash
uvicorn backend.api:app --reload --port 8000
```

## 6. Run the Streamlit frontend
```bash
streamlit run frontend/app.py
```

