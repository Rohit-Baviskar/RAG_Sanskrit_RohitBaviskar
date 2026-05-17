
from sentence_transformers import CrossEncoder

model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(query, docs):
    pairs = [[query, d] for d in docs]
    scores = model.predict(pairs)

    ranked = sorted(zip(scores, docs), reverse=True)
    return [d for _, d in ranked]
