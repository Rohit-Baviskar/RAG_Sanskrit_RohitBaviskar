
from retrieval.faiss_retriever import faiss_search
from retrieval.bm25_retriever import bm25_search

def hybrid_search(query):
    semantic = faiss_search(query)
    keyword = bm25_search(query)

    combined = list(dict.fromkeys(semantic + keyword))
    return combined[:5]
