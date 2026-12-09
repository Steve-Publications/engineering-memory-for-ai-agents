# Chapter 06 | Hybrid Retrieval: Combining Lexical and Semantic | python | source.md line 1424
def weighted_rrf(results_list, weights=None, k=60):
    if weights is None:
        weights = [1.0] * len(results_list)
    
    scores = {}
    for ranked_results, weight in zip(results_list, weights):
        for rank, doc_id in enumerate(ranked_results, start=1):
            scores[doc_id] = scores.get(doc_id, 0) + weight / (k + rank)
    return scores

# Trust BM25 more for this query type
rrf_scores = weighted_rrf([bm25_results, vector_results], weights=[1.5, 1.0])
