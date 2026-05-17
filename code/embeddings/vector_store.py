
import faiss
import numpy as np

index = faiss.IndexFlatL2(384)

def add_embeddings(embeddings):
    index.add(np.array(embeddings).astype('float32'))

def search(query_embedding, top_k=5):
    D, I = index.search(
        np.array([query_embedding]).astype('float32'),
        top_k
    )
    return I[0]
