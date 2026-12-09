# Chapter 06 | Reciprocal Rank Fusion and Multi-Signal Ranking | python | source.md line 1482
# Create a recency-ranked list (most recent first)
recency_results = get_memories_sorted_by_date(user_id, limit=50)

# Fuse with content-based hybrid results
content_results = hybrid_search(query, user_id, limit=20)

final_scores = reciprocal_rank_fusion([
    bm25_results,
    vector_results,
    recency_results  # Temporal signal as a third ranker
])
