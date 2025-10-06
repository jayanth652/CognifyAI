import faiss
import numpy as np
import json
from pathlib import Path

IDX_DIR = Path('storage/faiss')
IDX_DIR.mkdir(parents=True, exist_ok=True)

def build_index(stage_dir='pipeline/data/stage', dim=384):
    files = list(Path(stage_dir).glob('doc_*.json'))
    vectors = []
    meta = []
    for f in files:
        payload = json.loads(f.read_text())
        vectors.append(payload['embedding'])
        meta.append({'id': payload['id'], 'title': payload.get('title')})
    X = np.array(vectors).astype('float32')
    idx = faiss.IndexFlatL2(dim)
    idx.add(X)
    faiss.write_index(idx, str(IDX_DIR / 'cognify.faiss'))
    (IDX_DIR / 'meta.json').write_text(json.dumps(meta))
    print('FAISS index built')

if __name__ == '__main__':
    build_index()
