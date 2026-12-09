# Chapter 06 | Hybrid Retrieval: Combining Lexical and Semantic | python | source.md line 1376
# WRONG: scores are on incompatible scales
combined_score = bm25_score * 0.5 + cosine_similarity * 0.5
