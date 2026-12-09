# Chapter 15 | Stage 4: Consolidation, Forgetting and Temporal Reasoning | python | source.md line 4077
def store_with_dedup(self, content, user_id=None, type="semantic", confidence=0.7):
    # Semantic deduplication: search for similar existing memories
    embedding = self.embedding_model.encode(content).tolist()
    
    with self.conn.cursor() as cur:
        # The query vector is bound twice: projection and filter
        cur.execute("""
            SELECT id, content, confidence,
                   1 - (embedding <=> %s::vector) AS similarity
            FROM memories_vector
            WHERE 1 - (embedding <=> %s::vector) > 0.90
            AND is_active = TRUE
            LIMIT 5
        """, (embedding, embedding))
        
        similar = cur.fetchall()
    
    if similar:
        # Update existing memory instead of creating duplicate
        best_match = max(similar, key=lambda r: r["similarity"])
        self.conn.execute("""
            UPDATE memories_vector
            SET confidence = GREATEST(confidence, %s),
                updated_at = NOW()
            WHERE id = %s
        """, (confidence, best_match["id"]))
        self.conn.commit()
        return best_match["id"]  # Return existing ID
    
    # No duplicate found; store new memory
    return self.store_with_embedding(content, user_id, type, confidence)
