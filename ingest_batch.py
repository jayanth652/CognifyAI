import pandas as pd
import json
from pathlib import Path

SAMPLE_OUT = 'pipeline/data/raw'
Path(SAMPLE_OUT).mkdir(parents=True, exist_ok=True)

def ingest_csv(path):
    df = pd.read_csv(path)
    for i, row in df.iterrows():
        payload = {
            'id': int(row.get('id', i)),
            'title': row.get('title', ''),
            'text': row.get('text', ''),
            'source': row.get('source', 'sample')
        }
        out_path = Path(SAMPLE_OUT) / f"doc_{payload['id']}.json"
        out_path.write_text(json.dumps(payload))
    print(f'Ingested {len(df)} docs to {SAMPLE_OUT}')

if __name__ == '__main__':
    ingest_csv('sample_data/sample_articles.csv')
