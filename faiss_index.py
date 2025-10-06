import faiss
import numpy as np
import json
from pathlib import Path

IDX_DIR = Path('storage/faiss')
idx = faiss.read_index(str(IDX_DIR / 'cognify.faiss'))
meta = json.loads((IDX_DIR / 'meta.json').read_text())

def search_vector(query_vec, topk=5):
    q = np.array([query_vec]).astype('float32')
    D, I = idx.search(q, topk)
    results = []
    for score, idx_i in zip(D[0], I[0]):
        results.append({'meta': meta[idx_i], 'score': float(score)})
    return results
