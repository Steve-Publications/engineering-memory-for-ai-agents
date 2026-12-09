# Chapter 15 | Stage 4: Consolidation, Forgetting and Temporal Reasoning | python | source.md line 4159
def run_forgetting_policy(self, max_to_remove=100):
    """Remove low-importance, old, unused memories."""
    with self.conn.cursor() as cur:
        cur.execute("""
            SELECT id FROM memories_vector
            WHERE is_active = TRUE
            AND confidence < 0.5
            AND created_at < NOW() - INTERVAL '90 days'
            AND type != 'preference'  -- Protect preferences
            ORDER BY confidence ASC, created_at ASC
            LIMIT %s
        """, (max_to_remove,))
        
        to_remove = [row["id"] for row in cur.fetchall()]
        
        if to_remove:
            cur.execute("""
                UPDATE memories_vector SET is_active = FALSE
                WHERE id = ANY(%s::uuid[])
            """, (to_remove,))
            self.conn.commit()
    
    return len(to_remove)
