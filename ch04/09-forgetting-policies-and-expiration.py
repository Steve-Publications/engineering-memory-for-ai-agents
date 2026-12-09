# Chapter 04 | Forgetting Policies and Expiration | python | source.md line 758
def select_for_forgetting(memories, max_count, now):
    """Select up to max_count memories for forgetting (now = current time)."""
    candidates = [
        m for m in memories
        if m.is_active
        and m.importance < 0.2
        and (now - m.last_accessed).days > 90
        and m.type != 'user_preference'  # Protect certain types
    ]
    # Sort by lowest importance first
    candidates.sort(key=lambda m: m.importance)
    return candidates[:max_count]
