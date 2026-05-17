
from rank_bm25 import BM25Okapi

DOCUMENTS = []

tokenized_corpus = [doc.split() for doc in DOCUMENTS]
bm25 = BM25Okapi(tokenized_corpus) if tokenized_corpus else None

def bm25_search(query, top_k=5):
    if not bm25:
        return []
    scores = bm25.get_scores(query.split())
    ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    return [DOCUMENTS[i] for i in ranked[:top_k]]
