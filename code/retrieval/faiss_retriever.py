
from embeddings.embedding_model import embed_texts
from embeddings.vector_store import search

DOCUMENTS = []

def faiss_search(query):
    q = embed_texts([query])[0]
    ids = search(q)
    return [DOCUMENTS[i] for i in ids if i < len(DOCUMENTS)]
