# E-commerce AI Assistant Demo

A compact e-commerce AI assistant demo built to showcase hands-on experience with modern AI application development frameworks and end-to-end tooling. The project combines LangChain, an LLM, Neo4j-based retrieval, FastAPI, and a lightweight memory system to support natural-language product Q&A.

## Highlights

- Built an AI assistant workflow with **LangChain** for prompt orchestration, output parsing, question rewriting, and answer generation.
- Integrated **DeepSeek Chat** as the LLM for Cypher generation and natural-language responses.
- Used **Neo4j** as an external knowledge base for graph-based product retrieval.
- Implemented **RAG-style retrieval** with Neo4j graph queries plus vector/full-text entity alignment.
- Built a backend service with **FastAPI** and **Uvicorn**.
- Added a simple web chat UI with HTML, JavaScript, Marked.js, and DOMPurify.
- Integrated an in-memory **session memory system** using `session_id` to support multi-turn conversations and context-aware question rewriting.
- Managed local secrets through `.env` / `.env.example` to avoid exposing credentials in version control.

## Tech Stack

- **AI / LLM:** LangChain, DeepSeek Chat
- **Retrieval / Knowledge Base:** Neo4j, Cypher, Neo4j Vector Index, Neo4j Fulltext Index
- **Backend:** FastAPI, Uvicorn, Pydantic
- **Data / Sync:** MySQL, PyMySQL
- **ML Components:** HuggingFace Transformers, HuggingFace Embeddings, PyTorch
- **Frontend:** HTML, CSS, JavaScript, Marked.js, DOMPurify
- **Configuration:** `.env`, `.env.example`

## Project Structure

```text
.
|-- data/                       # Demo data and processed datasets
|-- main.py                     # Reserved project entry point
|-- src/
|   |-- configuration/
|   |   `-- config.py           # Environment-based configuration loader
|   |-- datasync/
|   |   |-- table_sync.py       # Syncs structured MySQL data to Neo4j
|   |   |-- text_sync.py        # Extracts text-based tags and writes them to Neo4j
|   |   `-- utils.py            # MySQL and Neo4j helper utilities
|   |-- ner/
|   |   |-- preprocess.py       # NER data preprocessing
|   |   |-- train.py            # NER model training script
|   |   |-- eval.py             # NER evaluation script
|   |   `-- predict.py          # NER inference helper
|   `-- web/
|       |-- app.py              # FastAPI app and API routes
|       |-- schemas.py          # Request / response models
|       |-- service.py          # Core assistant workflow
|       |-- utils.py            # Neo4j index utilities
|       `-- static/
|           `-- index.html      # Web chat interface
|-- .env.example                # Environment variable template
`-- .gitignore                  # Git ignore rules
```

## How It Works

1. The user sends a question from the web chat page.
2. The frontend sends the message and a browser `session_id` to the FastAPI backend.
3. The backend loads recent in-memory chat history for that session.
4. The LLM rewrites context-dependent questions into standalone questions.
5. LangChain prompts the LLM to generate a Neo4j Cypher query.
6. The system aligns entities through Neo4j vector/full-text retrieval.
7. Neo4j returns graph query results from the product knowledge base.
8. The LLM generates a final user-facing answer.
9. The conversation is stored in the session memory for follow-up questions.

## Run Locally

Create a local `.env` from the template:

```powershell
Copy-Item .env.example .env
```

Run the FastAPI app from the project root:

```powershell
$env:PYTHONPATH="D:\ecommerce_graph\ec_graph\src"
python -m uvicorn web.app:app --reload --host 0.0.0.0 --port 8000
```

Open:

```text
http://127.0.0.1:8000
```

## Notes

This is a demo project for showcasing practical AI application development experience, including LLM orchestration, RAG-style retrieval, graph database integration, backend API design, memory handling, and local configuration management.

The project is not intended as a production-ready system yet. Future improvements could include Cypher validation, persistent memory, stronger exception handling, and pinned dependencies.
