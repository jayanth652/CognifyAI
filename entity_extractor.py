import spacy
from pathlib import Path
import json
from sentence_transformers import SentenceTransformer

nlp = spacy.load('en_core_web_sm')
embedder = SentenceTransformer('all-MiniLM-L6-v2')
RAW_DIR = Path('pipeline/data/raw')

def extract_and_store():
    """Load raw docs, extract entities and embeddings, write to a staging folder for graph ingestion."""
    STAGE = Path('pipeline/data/stage')
    STAGE.mkdir(parents=True, exist_ok=True)
    for f in RAW_DIR.glob('doc_*.json'):
        doc = json.loads(f.read_text())
        text = doc.get('text', '')
        doc_nlp = nlp(text)
        entities = []
        for ent in doc_nlp.ents:
            entities.append({'text': ent.text, 'label': ent.label_})
        embedding = embedder.encode(text).tolist()
        payload = {'id': doc['id'], 'title': doc.get('title'), 'entities': entities, 'embedding': embedding}
        out = STAGE / f.name
        out.write_text(json.dumps(payload))
    print('Extraction complete')

if __name__ == '__main__':
    extract_and_store()
