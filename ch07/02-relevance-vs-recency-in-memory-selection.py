# Chapter 07 | Relevance vs Recency in Memory Selection | python | source.md line 1679
def select_memories_for_context(retrieved, recent, max_tokens):
    """
    retrieved: memories sorted by relevance score
    recent: memories sorted by recency (newest first)
    max_tokens: token budget for memories in context
    """
    selected = []
    used_tokens = 0
    seen_ids = set()
    
    # Reserve 30% of budget for recency, 70% for relevance
    relevance_budget = int(max_tokens * 0.7)
    recency_budget = max_tokens - relevance_budget
    
    # Fill from relevance-ranked results first
    for mem in retrieved:
        if mem["id"] in seen_ids:
            continue
        tokens = estimate_tokens(mem)
        if used_tokens + tokens > relevance_budget:
            break
        selected.append(mem)
        used_tokens += tokens
        seen_ids.add(mem["id"])
    
    # Fill remaining from recent memories
    for mem in recent:
        if mem["id"] in seen_ids:
            continue
        tokens = estimate_tokens(mem)
        if used_tokens + tokens > max_tokens:
            break
        selected.append(mem)
        used_tokens += tokens
        seen_ids.add(mem["id"])
    
    return selected
