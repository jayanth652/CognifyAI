from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from storage.faiss_index import search_vector
from sentence_transformers import SentenceTransformer

app = FastAPI(title='CognifyAI API')
embedder = SentenceTransformer('all-MiniLM-L6-v2')

class QueryIn(BaseModel):
    query: str
    topk: int = 5

@app.post('/semantic_search')
async def semantic_search(payload: QueryIn):
    vec = embedder.encode(payload.query).tolist()
    res = search_vector(vec, topk=payload.topk)
    return {'query': payload.query, 'results': res}

@app.get('/health')
async def health():
    return {'status': 'ok'}
