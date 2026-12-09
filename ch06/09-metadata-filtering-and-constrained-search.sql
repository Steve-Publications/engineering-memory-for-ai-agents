-- Chapter 06 | Metadata Filtering and Constrained Search | sql | source.md line 1458
CREATE INDEX idx_memories_user_embedding ON memories
    USING hnsw (embedding vector_cosine_ops)
    WHERE user_id = '00000000-0000-0000-0000-000000000000'  -- target user's UUID
    AND is_active = TRUE;
