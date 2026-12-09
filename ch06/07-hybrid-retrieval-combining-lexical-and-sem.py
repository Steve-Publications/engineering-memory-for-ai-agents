# Chapter 06 | Hybrid Retrieval: Combining Lexical and Semantic | python | source.md line 1395
def reciprocal_rank_fusion(results_list, k=60):
    """
    results_list: list of lists, each containing document IDs in ranked order
    Returns: dict mapping doc_id to RRF score
    """
    scores = {}
    for ranked_results in results_list:
        for rank, doc_id in enumerate(ranked_results, start=1):
            score_contribution = 1 / (k + rank)
            scores[doc_id] = scores.get(doc_id, 0) + score_contribution
    return scores

# Example usage
bm25_results = ["doc-3", "doc-1", "doc-5", "doc-2"]  # BM25 ranked list
vector_results = ["doc-1", "doc-3", "doc-4", "doc-2"]  # Vector ranked list

rrf_scores = reciprocal_rank_fusion([bm25_results, vector_results])
# doc-1 appears at rank 2 in BM25 and rank 1 in vector: high RRF score
# doc-3 appears at rank 1 in BM25 and rank 2 in vector: similarly high
# doc-4 appears only in vector results at rank 3: lower score

final_ranking = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)
