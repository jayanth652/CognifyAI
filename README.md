# CognifyAI

CognifyAI is an end-to-end prototype of a self-evolving knowledge graph system: ingesting streaming and batch data, extracting entities/relations, embedding content, indexing vectors, and exposing semantic APIs and dashboards.

## Features
- Multi-source ingestion (batch + streaming)
- NLP entity & relation extraction (HuggingFace + spaCy)
- Semantic embeddings + FAISS vector store
- Knowledge graph storage in Neo4j
- GNN scaffold for relationship prediction
- FastAPI for semantic queries and API serving
- Streamlit UI for exploration
- Airflow DAG for orchestration and MLflow for model tracking

## Quickstart (local development)
1. Clone repo
2. Create and activate a Python 3.10+ virtualenv
3. `pip install -r requirements.txt`
4. Start services (Neo4j, Redis, etc.) or run `docker-compose up` for local dev
5. Run sample ingestion: `python pipeline/scripts/ingest_batch.py sample_data/sample_articles.csv`
6. Start API: `uvicorn api.main:app --reload`
7. Open `http://localhost:8501` for Streamlit UI

## Project Structure
See repository tree in README

## How to contribute
- Follow tests in `/tests`
- Use MLflow for experiments
