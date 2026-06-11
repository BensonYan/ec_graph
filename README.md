# E-commerce Graph Assistant

An e-commerce AI assistant demo built with LangChain, Neo4j, and a graph-based RAG workflow. The project uses a Neo4j knowledge graph to model product relationships and combines large language models with external knowledge retrieval to answer product, brand, category, SKU, attribute, and tag-related questions.

## Overview

This project targets an intelligent customer service scenario for e-commerce data. Users can ask natural-language questions, and the backend will generate Cypher queries, align entities through hybrid retrieval, query the Neo4j graph database, and generate a final natural-language answer.

Core capabilities:

- FastAPI backend with a lightweight web chat interface.
- LangChain-based orchestration for LLM calls, prompt templates, output parsing, and graph retrieval.
- DeepSeek Chat integration for Cypher generation, question rewriting, and answer generation.
- Neo4j knowledge graph for product relationships.
- Neo4j vector and full-text indexes for hybrid entity alignment.
- MySQL-to-Neo4j synchronization for structured e-commerce business tables.
- BERT-based NER pipeline for extracting semantic tags from product descriptions.
- In-memory session history with `session_id` support for multi-turn conversations.
- `.env`-based local configuration to avoid leaking credentials and API keys.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- LangChain
- DeepSeek Chat
- Neo4j
- Neo4j Vector Index / Fulltext Index
- HuggingFace Transformers
- HuggingFace Embeddings
- PyTorch
- MySQL / PyMySQL
- Pydantic
- Marked.js / DOMPurify

## Project Structure

```text
.
|-- data/                       # NER raw and processed datasets
|-- main.py                     # Reserved project entry point
|-- src/
|   |-- configuration/
|   |   `-- config.py           # Loads .env and exports project configuration
|   |-- datasync/
|   |   |-- table_sync.py       # Synchronizes structured MySQL tables to Neo4j
|   |   |-- text_sync.py        # Extracts product tags and writes them to Neo4j
|   |   `-- utils.py            # MySQL reader and Neo4j writer utilities
|   |-- ner/
|   |   |-- preprocess.py       # NER dataset preprocessing
|   |   |-- train.py            # NER model training
|   |   |-- eval.py             # NER model evaluation
|   |   `-- predict.py          # NER prediction and entity extraction
|   `-- web/
|       |-- app.py              # FastAPI application entry point
|       |-- schemas.py          # Request and response schemas
|       |-- service.py          # Core assistant workflow
|       |-- utils.py            # Neo4j index utilities
|       `-- static/
|           `-- index.html      # Web chat page
|-- .env.example                # Environment variable template
`-- .gitignore                  # Git ignore rules
```

## Assistant Workflow

When a user submits a question from the web page, the system follows this flow:

1. The frontend creates or reads a browser `session_id` and sends it with the user message to `/api/chat`.
2. The backend loads recent in-memory conversation history for that `session_id`.
3. If history exists, the LLM rewrites the current question into a standalone question.
4. The LLM generates a Cypher query based on the rewritten question and the Neo4j schema.
5. The system identifies entities that need alignment and searches Neo4j vector/full-text indexes.
6. The backend executes the Cypher query against Neo4j.
7. The LLM generates a final natural-language answer from the query result.
8. The original user question and assistant answer are saved back into the session history.

## Knowledge Graph

Neo4j is used as the product knowledge graph. The main node types include:

- `Trademark`: brand
- `Category1`, `Category2`, `Category3`: category hierarchy
- `SPU`: standard product unit
- `SKU`: stock keeping unit
- `BaseAttrName`, `BaseAttrValue`: platform attribute names and values
- `SaleAttrName`, `SaleAttrValue`: sales attribute names and values
- `Tag`: semantic tags extracted from product descriptions

Main relationship types:

- `Belong`: ownership or hierarchy relationships, such as SKU to SPU, SPU to category, and SPU to brand.
- `Have`: attribute or tag relationships, such as SPU to sales attributes, SKU to base attributes, and SPU to tags.

## Configuration

The project reads configuration from a local `.env` file. Only `.env.example` should be committed to GitHub. Do not commit your real `.env` file.

Create a local `.env` from the template:

```powershell
Copy-Item .env.example .env
```

Required environment variables:

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DATABASE=gmall

NEO4J_URI=neo4j://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=

DEEPSEEK_API_KEY=

MODEL_NAME=google-bert/bert-base-chinese
BATCH_SIZE=2
EPOCHS=5
LEARNING_RATE=0.00005
SAVE_STEPS=20

HF_ENDPOINT=https://hf-mirror.com
```

The `.gitignore` file ignores `.env` and `.env.*`, while keeping `.env.example` trackable.

## Installation

This project currently does not include a pinned `requirements.txt`. Install the main dependencies according to your environment:

```powershell
pip install fastapi uvicorn pydantic pymysql neo4j
pip install langchain langchain-core langchain-deepseek langchain-huggingface langchain-neo4j neo4j-graphrag
pip install torch transformers datasets evaluate seqeval python-dotenv json-repair
```

It is recommended to freeze dependencies before publishing or deploying:

```powershell
pip freeze > requirements.txt
```

## Running the Web App

The source code is under `src`. In PyCharm, mark `src` as `Sources Root`. When running from the command line, add `src` to `PYTHONPATH`.

PowerShell example:

```powershell
cd D:\ecommerce_graph\ec_graph
$env:PYTHONPATH="D:\ecommerce_graph\ec_graph\src"
python -m uvicorn web.app:app --reload --host 0.0.0.0 --port 8000
```

Open the web UI:

```text
http://127.0.0.1:8000
```

Chat API:

```http
POST /api/chat
Content-Type: application/json

{
  "session_id": "browser-session-id",
  "message": "What Apple products do you have?"
}
```

Response:

```json
{
  "message": "..."
}
```

## Data Synchronization

### 1. Sync Structured Product Data

`src/datasync/table_sync.py` reads structured product data from MySQL and writes category, brand, SPU, SKU, and attribute nodes and relationships to Neo4j.

```powershell
$env:PYTHONPATH="D:\ecommerce_graph\ec_graph\src"
python src\datasync\table_sync.py
```

### 2. Train the NER Model

Preprocess NER data:

```powershell
$env:PYTHONPATH="D:\ecommerce_graph\ec_graph\src"
python src\ner\preprocess.py
```

Train the model:

```powershell
$env:PYTHONPATH="D:\ecommerce_graph\ec_graph\src"
python src\ner\train.py
```

The trained model is saved by default to:

```text
checkpoints/ner/best_model
```

### 3. Extract Product Tags

`src/datasync/text_sync.py` loads the trained NER model, extracts tags from product descriptions, and writes `Tag` nodes and `Have` relationships to Neo4j.

```powershell
$env:PYTHONPATH="D:\ecommerce_graph\ec_graph\src"
python src\datasync\text_sync.py
```

### 4. Create Neo4j Indexes

`src/web/utils.py` creates full-text and vector indexes for graph entity alignment.

```powershell
$env:PYTHONPATH="D:\ecommerce_graph\ec_graph\src"
python src\web\utils.py
```

The assistant currently expects these indexes:

- `trademark_vector_index` / `trademark_fulltext_index`
- `spu_vector_index` / `spu_fulltext_index`
- `sku_vector_index` / `sku_fulltext_index`
- `category1_vector_index` / `category1_fulltext_index`
- `category2_vector_index` / `category2_fulltext_index`
- `category3_vector_index` / `category3_fulltext_index`

## Current Limitations

- This is a demo project and does not yet include production-grade error handling, authentication, authorization, or logging.
- LLM-generated Cypher can be unstable for complex graph queries. Cypher validation, automatic repair, or query templates are recommended.
- Session history is stored in process memory and is lost after service restart.
- The project does not yet include a pinned `requirements.txt`.
- Local runtime artifacts such as `.env`, `logs/`, and `checkpoints/` should not be committed.

## Roadmap

- Add Cypher validation and automatic repair for invalid LLM-generated queries.
- Template complex product-detail queries to reduce Cypher generation failures.
- Persist session memory with Redis, SQLite, MySQL, or another storage backend.
- Add vector indexes for more node types such as `Tag` if they need entity alignment.
- Add `requirements.txt`, startup scripts, and automated tests.
- Add API-level exception handling to avoid raw 500 responses.

## License

No license has been specified yet. Add a `LICENSE` file before publishing this project as open source.
