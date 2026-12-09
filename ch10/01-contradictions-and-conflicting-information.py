# Chapter 10 | Contradictions and Conflicting Information | python | source.md line 2530
def detect_conflicts(new_memory, existing_memories):
    """Check if new memory contradicts existing ones."""
    conflicts = []
    for existing in existing_memories:
        # Semantic similarity check for related content
        similarity = cosine_similarity(
            embed(new_memory.content),
            embed(existing.content)
        )
        if similarity > 0.85:  # Very similar topics
            # Check if claims differ (simplified; real implementation needs NLP analysis)
            if not claims_compatible(new_memory.content, existing.content):
                conflicts.append({
                    "new": new_memory,
                    "existing": existing,
                    "similarity": similarity
                })
    return conflicts
