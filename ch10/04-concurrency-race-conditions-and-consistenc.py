# Chapter 10 | Concurrency, Race Conditions and Consistency | python | source.md line 2647
def upsert_memory(memory_id, content, **kwargs):
    """Insert or update: safe to call multiple times with same arguments."""
    existing = get_memory(memory_id)
    if existing and existing.content == content:
        return  # Already correct; no-op
    # Insert or update
