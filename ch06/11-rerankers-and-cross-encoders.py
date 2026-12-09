# Chapter 06 | Rerankers and Cross-Encoders | python | source.md line 1526
from sentence_transformers import CrossEncoder

# Load a reranker model
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

def rerank_candidates(query, candidates, top_k=10):
    """
    candidates: list of memory dicts with 'content' field
    Returns: top_k memories sorted by reranker score
    """
    pairs = [(query, c['content']) for c in candidates]
    scores = reranker.predict(pairs)
    
    # Combine scores with candidates and sort
    scored = list(zip(candidates, scores))
    scored.sort(key=lambda x: x[1], reverse=True)
    
    return [c for c, s in scored[:top_k]]
