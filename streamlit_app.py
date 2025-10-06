import streamlit as st
import requests

st.title('CognifyAI — Knowledge Graph Explorer')
query = st.text_input('Ask something about the ingested corpus')
if st.button('Search') and query:
    try:
        res = requests.post('http://localhost:8000/semantic_search', json={'query': query, 'topk': 5}).json()
        st.write(res)
    except Exception as e:
        st.error(f'API request failed: {e}')
