# Lightweight relation extraction: dependency-rule-based with transformer fallback
import spacy
from transformers import pipeline

nlp = spacy.load('en_core_web_sm')
re_pipe = pipeline('zero-shot-classification', model='facebook/bart-large-mnli')

RELATION_TYPES = ['part_of', 'works_at', 'affiliated_with', 'acquired', 'partner_of']

def extract_relations(text, entities):
    # naive: for every pair, attempt to classify relation via zero-shot
    relations = []
    for i, e1 in enumerate(entities):
        for j, e2 in enumerate(entities):
            if i >= j: continue
            hypothesis = [f"{e1['text']} is {rel} {e2['text']}" for rel in RELATION_TYPES]
            res = re_pipe(text, RELATION_TYPES)
            # choose top label
            label = res['labels'][0]
            score = res['scores'][0]
            if score > 0.7:
                relations.append({'source': e1['text'], 'target': e2['text'], 'relation': label, 'score': float(score)})
    return relations
